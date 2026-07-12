"""
Simple diagnostic - Check token and try posting
"""
import os
import sys
from dotenv import load_dotenv
import requests
import json

load_dotenv()

token = os.getenv("META_ACCESS_TOKEN")
page_id = os.getenv("FACEBOOK_PAGE_ID")

print("\n" + "="*80)
print("FACEBOOK TOKEN DIAGNOSTIC")
print("="*80 + "\n")

print("Token: " + token[:40] + "...")
print("Page ID: " + page_id + "\n")

# Test 1: Token validity
print("TEST 1: Token Validity")
print("-"*80)
url = "https://graph.facebook.com/me?access_token=" + token
try:
    r = requests.get(url, timeout=10)
    data = r.json()
    if "error" in data:
        print("ERROR: " + data['error'].get('message', 'Unknown'))
    else:
        print("OK: Token valid")
        print("User: " + data.get('name', 'N/A'))
except Exception as e:
    print("ERROR: " + str(e))

print()

# Test 2: Page access
print("TEST 2: Page Access")
print("-"*80)
url = "https://graph.facebook.com/" + page_id + "?access_token=" + token
try:
    r = requests.get(url, timeout=10)
    data = r.json()
    if "error" in data:
        print("ERROR: " + data['error'].get('message', 'Unknown'))
    else:
        print("OK: Page accessible")
        print("Page: " + data.get('name', 'N/A'))
except Exception as e:
    print("ERROR: " + str(e))

print()

# Test 3: Try posting
print("TEST 3: Try Posting")
print("-"*80)
test_msg = "Test from AI Agent"
url = "https://graph.facebook.com/v19.0/" + page_id + "/feed"
params = {
    "message": test_msg,
    "access_token": token
}

try:
    r = requests.post(url, data=params, timeout=10)
    data = r.json()

    if "error" in data:
        error = data['error']
        print("ERROR: " + error.get('message', 'Unknown'))
        print("Code: " + str(error.get('code', 'N/A')))

        # Diagnosis
        if "403" in str(error.get('code')):
            print("\nDIAGNOSIS: Permission error - token missing pages_manage_posts")
        elif "401" in str(error.get('code')):
            print("\nDIAGNOSIS: Token invalid or expired")
        else:
            print("\nDIAGNOSIS: Check error above")
    else:
        print("SUCCESS! Post created")
        print("Post ID: " + data.get('id', 'N/A'))

except Exception as e:
    print("ERROR: " + str(e))

print()
print("="*80)
print("TEST COMPLETE")
print("="*80 + "\n")
