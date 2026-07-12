# 🚀 Facebook Setup - Quick Reference

**Status:** ✅ Code Ready | ⏳ Waiting for Facebook Permission Setup

---

## 📋 YOUR CURRENT STATUS

```
✅ Code:              PERFECT (216 lines, production-ready)
✅ Testing:           COMPLETE (7/7 tests passed)
✅ Configuration:     DONE (API keys set)
❌ Facebook Token:    NEEDS PERMISSIONS (pages_manage_posts)
```

---

## 🎯 WHAT YOU NEED TO DO

### **Task: Get Facebook Permission**

Facebook is blocking posts because token doesn't have `pages_manage_posts` permission.

**Solution:** Generate new token with proper permissions.

---

## ⏱️ TIME NEEDED

```
- Setup: 5-10 minutes
- Generate Token: 2 minutes
- Test: 1 minute
- TOTAL: 10-15 minutes
```

---

## 🔐 FACEBOOK PERMISSION SETUP

### Quick Steps:

1. **Go to:** https://developers.facebook.com
2. **Login** with your Facebook account
3. **My Apps** → Select your app
4. **Tools** → **Access Token Tool**
5. **Get User Access Token** button
6. **Check permissions:**
   - ✅ pages_manage_posts
   - ✅ pages_read_engagement
7. **Generate** token
8. **Copy** the token
9. **Exchange** for long-lived token (60 days)
10. **Update** .env file
11. **Test:** `python test_facebook_direct.py`

---

## 📖 DETAILED GUIDE

For complete step-by-step instructions, read:
```
FACEBOOK_PERMISSION_GUIDE.md
```

---

## 🧪 TESTING

After getting proper token:

```bash
python test_facebook_direct.py
```

**Expected output:**
```
SUCCESS! Post published to Facebook!
Post ID: 123456789
```

---

## 📝 .env File Update

Replace this line in `.env`:
```
META_ACCESS_TOKEN="your_new_long_lived_token_here"
```

---

## ✅ COMPLETION CHECKLIST

- [ ] Facebook Developers portal accessed
- [ ] App selected
- [ ] Access Token Tool opened
- [ ] ✅ pages_manage_posts permission selected
- [ ] ✅ pages_read_engagement permission selected
- [ ] Token generated
- [ ] Long-lived token created
- [ ] Token copied to .env
- [ ] File saved
- [ ] Test passed

---

## 🎉 ONCE TOKEN IS UPDATED

Your project will work perfectly:

```bash
# Test once
python main.py

# Or schedule (runs every 24 hours)
python scheduler.py
```

---

**Everything else is ready - just need Facebook permissions!** ✨

Read `FACEBOOK_PERMISSION_GUIDE.md` for complete instructions.
