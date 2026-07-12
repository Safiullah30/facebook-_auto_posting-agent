"""
Diagnostic test - Check token validity and permissions
"""
import os
import sys
from dotenv import load_dotenv
import requests
import json

load_dotenv()

print("\n" + "="*80)
print("FACEBOOK TOKEN DIAGNOSTIC TEST")
print("="*80 + "\n")

# Get credentials
token = os.getenv("META_ACCESS_TOKEN")
page_id = os.getenv("FACEBOOK_PAGE_ID")

print(f"Token: {token[:40]}...")
print(f"Page ID: {page_id}\n")

if not token or not page_id:
    print("ERROR: Missing credentials in .env")
    sys.exit(1)

# Test 1: Check token validity
print("="*80)
print("TEST 1: Check Token Validity")
print("="*80 + "\n")

url = f"https://graph.facebook.com/me?access_token={token}"
try:
    response = requests.get(url, timeout=10)
    data = response.json()

    if "error" in data:
        print(f"ERROR: {data['error'].get('message', 'Unknown')}")
    else:
        print(f"✅ Token Valid!")
        print(f"User: {data.get('name', 'N/A')}")
        print(f"ID: {data.get('id', 'N/A')}\n")
except Exception as e:
    print(f"ERROR: {str(e)}\n")

# Test 2: Check token permissions
print("="*80)
print("TEST 2: Check Token Permissions")
print("="*80 + "\n")

url = f"https://graph.facebook.com/me/permissions?access_token={token}"
try:
    response = requests.get(url, timeout=10)
    data = response.json()

    if "error" in data:
        print(f"ERROR: {data['error'].get('message', 'Unknown')}")
    else:
        perms = data.get('data', [])
        if perms:
            print(f"Permissions granted ({len(perms)}):")
            for perm in perms:
                status = perm.get('status', 'unknown')
                name = perm.get('permission', 'unknown')
                print(f"  - {name}: {status}")

            # Check required permissions
            print("\n" + "-"*40)
            perm_names = [p['permission'] for p in perms]

            if 'pages_manage_posts' in perm_names:
                print("✅ pages_manage_posts: FOUND")
            else:
                print("❌ pages_manage_posts: MISSING (NEEDED!)")

            if 'pages_read_engagement' in perm_names:
                print("✅ pages_read_engagement: FOUND")
            else:
                print("❌ pages_read_engagement: MISSING (NEEDED!)")
        else:
            print("No permissions found!")
except Exception as e:
    print(f"ERROR: {str(e)}")

# Test 3: Check page access
print("\n" + "="*80)
print("TEST 3: Check Page Access")
print("="*80 + "\n")

url = f"https://graph.facebook.com/{page_id}?access_token={token}"
try:
    response = requests.get(url, timeout=10)
    data = response.json()

    if "error" in data:
        error = data['error']
        print(f"ERROR: {error.get('message', 'Unknown')}")
        print(f"Code: {error.get('code', 'N/A')}\n")
    else:
        print(f"✅ Page Accessible!")
        print(f"Page Name: {data.get('name', 'N/A')}")
        print(f"Page ID: {data.get('id', 'N/A')}\n")
except Exception as e:
    print(f"ERROR: {str(e)}\n")

# Test 4: Try posting (final test)
print("="*80)
print("TEST 4: Try Posting to Facebook")
print("="*80 + "\n")

test_message = "Test post from AI Social Media Agent - " + str(os.urandom(4).hex())
url = f"https://graph.facebook.com/v19.0/{page_id}/feed"
params = {
    "message": test_message,
    "access_token": token
}

try:
    response = requests.post(url, data=params, timeout=10)
    data = response.json()

    if "error" in data:
        error = data['error']
        print(f"ERROR: {error.get('message', 'Unknown')}")
        print(f"Code: {error.get('code', 'N/A')}")
        print(f"Type: {error.get('type', 'N/A')}\n")

        if "403" in str(error.get('code')) or "permission" in error.get('message', '').lower():
            print("ISSUE: Permission problem - need pages_manage_posts")
        elif "401" in str(error.get('code')):
            print("ISSUE: Token invalid or expired")
        else:
            print("ISSUE: Check error message above")
    else:
        print(f"✅ SUCCESS! Post created!")
        print(f"Post ID: {data.get('id', 'N/A')}")
        print(f"Message: {test_message}\n")
except Exception as e:
    print(f"ERROR: {str(e)}\n")

print("="*80)
print("DIAGNOSTIC TEST COMPLETE")
print("="*80 + "\n")

print("SUMMARY:")
print("Check the output above to see what's failing.")
print("If permissions are missing, you need to:")
print("1. Generate new token with proper permissions")
print("2. Make sure pages_manage_posts is CHECKED")
print("3. Make sure pages_read_engagement is CHECKED")
print("4. Update .env with new token")
print("\n")
