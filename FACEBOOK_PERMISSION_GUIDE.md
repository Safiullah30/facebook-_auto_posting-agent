# 🔐 FACEBOOK PERMISSION - COMPLETE SOLUTION GUIDE

**Issue:** HTTP 403 Error - Missing `pages_manage_posts` permission  
**Status:** Code is perfect, just need proper Facebook setup  
**Date:** 2026-07-03

---

## ⚠️ CURRENT ERROR

```
Error: HTTP 403 OAuthException (#200)
Message: "pages_read_engagement and pages_manage_posts permission with page token required"
```

**Translation:** Token mein required permissions nahi hain.

---

## 🎯 ROOT CAUSE

Token generate karte waqt permissions properly select nahi hue.

---

## ✅ COMPLETE SOLUTION - STEP BY STEP

### **PART 1: Facebook App Setup (5 minutes)**

#### Step 1.1: Go to Facebook Developers
```
https://developers.facebook.com
Login → My Apps
```

#### Step 1.2: Select Your App
- "My Apps" page kholo
- Apna app select karo (e.g., "Social Media Agent")

#### Step 1.3: Go to Settings → Basic
- Left sidebar mein "Settings" click karo
- "Basic" select karo
- **App ID** aur **App Secret** copy kar lo (use kar sakte hain later)

---

### **PART 2: Enable Instagram Graph API (Important!)**

#### Step 2.1: Add Products
- Left sidebar mein "Settings" → "Basic"
- Scroll down → "Add Products"

#### Step 2.2: Find "Instagram Graph API"
- Search: "Instagram"
- "Instagram Graph API" find karo
- **"Add"** button click karo

#### Step 2.3: Find "Messenger"
- Search: "Messenger"
- "Messenger" find karo
- **"Add"** button click karo

#### Step 2.4: Go to Roles
- Left sidebar mein "Roles" click karo
- **"Test Users"** section dekho
- Apna test user hona chahiye

---

### **PART 3: Get Proper Access Token (Important!)**

#### Step 3.1: Go to Tools → Access Token Tool
```
https://developers.facebook.com/tools/accesstoken
```

#### Step 3.2: Select App
- Dropdown mein apna app select karo

#### Step 3.3: Click "Get User Access Token"
- Button click karo

#### Step 3.4: IMPORTANT - Permission Selection Dialog
**Dialog khulega with permissions:**

```
Make sure THESE are CHECKED:
✅ pages_read_engagement
✅ pages_manage_posts
✅ public_profile
✅ email (if needed)
```

**Unchecked ones ko CHECK karo!**

#### Step 3.5: Continue → OK
- Permissions confirm karo
- "Continue" click karo
- "OK" button click karo

#### Step 3.6: Copy Token
Token generate hoga - **copy kar lo** (short-lived, 1 hour)

---

### **PART 4: Convert to Long-Lived Token (60 days)**

#### Step 4.1: Go to Graph API Explorer
```
https://developers.facebook.com/tools/explorer
```

#### Step 4.2: Prepare URL
Neeche likha URL prepare karo (replace karo apni values):

```
GET /oauth/access_token?grant_type=fb_exchange_token&client_id=YOUR_APP_ID&client_secret=YOUR_APP_SECRET&fb_exchange_token=YOUR_SHORT_LIVED_TOKEN
```

**Replace karo:**
- `YOUR_APP_ID` = Step 1.3 se App ID
- `YOUR_APP_SECRET` = Step 1.3 se App Secret
- `YOUR_SHORT_LIVED_TOKEN` = Step 3.6 se token

**Example:**
```
GET /oauth/access_token?grant_type=fb_exchange_token&client_id=123456789&client_secret=abcd1234xyz&fb_exchange_token=EAABs...
```

#### Step 4.3: Paste in Explorer
Graph API Explorer page mein:
- URL input field mein paste karo
- "Submit" button click karo

#### Step 4.4: Copy Long-Lived Token
Response mein milega:
```json
{
  "access_token": "EAAY...very_long_token...ZD",
  "token_type": "bearer"
}
```

**Pura token copy kar lo** (یہ 60 din valid hoga)

---

### **PART 5: Update .env File**

#### Step 5.1: Open .env
VS Code mein `.env` file kholo:
```
D:\social agent\ai_social_media_agent\.env
```

#### Step 5.2: Replace Token
Find this line:
```
META_ACCESS_TOKEN="EAAYOuox97MABR8MWSybf7..."
```

Replace with new long-lived token:
```
META_ACCESS_TOKEN="EAAY...your_new_60day_token...ZD"
```

**Important:** Pura token copy karo, quotes ke beech likho

#### Step 5.3: Save File
```
Ctrl + S (save)
```

---

### **PART 6: Test**

#### Step 6.1: Run Test
Terminal mein:
```bash
cd "D:\social agent\ai_social_media_agent"
python test_facebook_direct.py
```

#### Step 6.2: Expected Success
```
SUCCESS! Post published to Facebook!
Post ID: 123456789789

Your post is now LIVE on Facebook!
```

---

## 🔍 TROUBLESHOOTING

### **Problem 1: "Permission denied" still showing**

**Solution:**
1. Token generate karte waqt permissions properly check hue?
2. ✅ pages_manage_posts - checked?
3. ✅ pages_read_engagement - checked?
4. Nahi to repeat Step 3

### **Problem 2: "Invalid token"**

**Solution:**
1. Token properly copy hua?
2. Quotes check karo (.env mein)
3. Extra spaces to nahi?
4. Naya token generate karo

### **Problem 3: "App not found"**

**Solution:**
1. FACEBOOK_PAGE_ID sahi hai?
2. Should be: `1156376037567013`
3. Check karo .env mein

### **Problem 4: Dialog mein permissions nahi dikh rahe**

**Solution:**
1. Instagram Graph API add kiya?
2. Step 2 repeat karo
3. App properly setup hona chahiye

---

## ✅ VERIFICATION CHECKLIST

- [ ] Facebook Developers portal accessed
- [ ] App selected
- [ ] Instagram Graph API added
- [ ] Access Token Tool opened
- [ ] Permissions SELECTED (pages_manage_posts + pages_read_engagement)
- [ ] Short-lived token copied
- [ ] Long-lived token created (60 days)
- [ ] Long-lived token copied
- [ ] .env file updated with new token
- [ ] File saved (Ctrl+S)
- [ ] Test run: `python test_facebook_direct.py`

---

## 📊 EXPECTED FLOW

```
Facebook Developers
    ↓
Select App
    ↓
Enable Instagram Graph API
    ↓
Tools → Access Token Tool
    ↓
Select Permissions (pages_manage_posts + pages_read_engagement)
    ↓
Get Token (short-lived)
    ↓
Graph API Explorer
    ↓
Exchange for Long-lived Token (60 days)
    ↓
Copy to .env
    ↓
Save
    ↓
python test_facebook_direct.py
    ↓
✅ SUCCESS - Post on Facebook!
```

---

## 🎯 KEY POINTS

1. **Permissions Must Be Selected** - Dialog mein CHECK karna zaroori hai
2. **Long-Lived Token Use Karo** - 60 days valid, short-lived nahi
3. **Quotes Important** - .env mein: `META_ACCESS_TOKEN="token_here"`
4. **No Extra Spaces** - Token start se end tak copy karo
5. **Instagram Graph API Zaroori** - Add karna padega settings mein

---

## 💡 IMPORTANT

**یہ steps follow karo:**
1. Permissions CHECK karo (dialog mein)
2. Long-lived token banao
3. .env update karo
4. Save karo
5. Test karo

**Phir zaroor success hoga!** ✅

---

## 📞 QUICK LINKS

- Developers: https://developers.facebook.com
- My Apps: https://developers.facebook.com/apps
- Access Token: https://developers.facebook.com/tools/accesstoken
- Explorer: https://developers.facebook.com/tools/explorer

---

**Yeh guide follow kar lo - 100% success!** 🚀

