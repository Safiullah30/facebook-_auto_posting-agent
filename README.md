# AI Social Media Agent

Ek powerful automated social media content generation aur publishing tool jo Google Gemini API use karta hai content banane ke liye aur Meta Graph API use karta hai Facebook aur Instagram par post karne ke liye.

## ✨ Features

- **AI-Powered Content Generation**: Google Gemini API se engaging social media posts aur hashtags generate karte hain
- **Multi-Platform Publishing**: Facebook aur Instagram dono par automatically post karte hain
- **Scheduled Publishing**: APScheduler use karke scheduled posts set kar sakte ho
- **Comprehensive Error Handling**: Detailed error messages aur logging ke saath
- **Instagram Image Support**: Instagram par image ke saath posts publish karte hain (zaroori hai)
- **Detailed Logging**: Complete debugging information ke liye detailed logs

## 🛠️ Installation

### Prerequisites
- Python 3.8 ya upar
- Google Gemini API key
- Meta (Facebook/Instagram) Access Token
- Facebook Page ID
- Instagram Business Account ID

### Steps

1. **Repository clone karo:**
   ```bash
   git clone <repository-url>
   cd ai_social_media_agent
   ```

2. **Virtual environment banao (optional lekin recommended):**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Dependencies install karo:**
   ```bash
   pip install -r requirements.txt
   ```

4. **`.env` file configure karo:**
   ```bash
   cp .env.example .env
   # Ya manually .env file banao with following variables:
   ```

   `.env` file mein:
   ```
   GEMINI_API_KEY="your_gemini_api_key_here"
   META_ACCESS_TOKEN="your_meta_access_token_here"
   FACEBOOK_PAGE_ID="your_facebook_page_id_here"
   INSTAGRAM_BUSINESS_ACCOUNT_ID="your_instagram_business_account_id_here"
   ```

## 📋 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GEMINI_API_KEY` | Google Gemini API key | ✅ Yes |
| `META_ACCESS_TOKEN` | Meta platform access token | ✅ Yes |
| `FACEBOOK_PAGE_ID` | Facebook page ki unique ID | ✅ Yes (Facebook ke liye) |
| `INSTAGRAM_BUSINESS_ACCOUNT_ID` | Instagram business account ID | ✅ Yes (Instagram ke liye) |

### API Keys Kaise Get Karo?

#### Google Gemini API
1. Google AI Studio (https://aistudio.google.com) pe jao
2. "Get API Key" button click karo
3. API key copy karo aur `.env` file mein paste karo

#### Meta Access Token
1. Facebook Developers (https://developers.facebook.com) pe jao
2. App create karo
3. Instagram Graph API access enable karo
4. Long-lived access token generate karo
5. Token `.env` file mein paste karo

#### Facebook Page ID
- Facebook page ke URL se last part hai ya Graph API से fetch kar sakte ho

#### Instagram Business Account ID
- Meta Business Suite se ya Graph API से fetch kar sakte ho

## 🚀 Usage

### Method 1: Direct Execution (Ek baar run karo)

```bash
python main.py
```

Yeh content generate karega aur Facebook + Instagram par post karega.

### Method 2: Scheduled Execution (Automated)

```bash
python scheduler.py
```

Yeh scheduler ko start karega jo har 24 hours (1 din) mein automatically content post karega.

**Frequency change karne ke liye:**

`scheduler.py` mein is line ko modify karo:
```python
start_scheduler(interval_hours=24)  # 24 = daily, 12 = every 12 hours, 6 = every 6 hours
```

## 📁 File Structure

```
ai_social_media_agent/
├── main.py              # Main application logic
├── scheduler.py         # Scheduler for automated runs
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (local, git ignore karo)
├── .env.example        # Template for .env file
└── README.md           # This file
```

## 🔧 Functions

### `generate_social_media_content(prompt, image_url=None)`
Google Gemini API use karke social media content generate karta hai.

**Parameters:**
- `prompt` (str): Content generation ke liye prompt
- `image_url` (str, optional): Image URL include karne ke liye

**Returns:**
```python
{
    "post_content": "Generated post text",
    "hashtags": "#AI #Technology #Innovation",
    "image_url": "https://example.com/image.jpg"
}
```

### `publish_to_facebook(page_id, access_token, message)`
Facebook page par post publish karta hai.

**Parameters:**
- `page_id` (str): Facebook page ID
- `access_token` (str): Meta access token
- `message` (str): Post message

**Returns:**
```python
{
    "success": True/False,
    "error": "Error message if failed",
    "post_id": "Facebook post ID if successful"
}
```

### `publish_to_instagram(business_account_id, access_token, message, image_url)`
Instagram par post publish karta hai **image ke saath**.

⚠️ **IMPORTANT**: Instagram ke liye image URL **zaroori hai**!

**Parameters:**
- `business_account_id` (str): Instagram business account ID
- `access_token` (str): Meta access token
- `message` (str): Post caption
- `image_url` (str): **REQUIRED** - Image ka URL

**Returns:**
```python
{
    "success": True/False,
    "error": "Error message if failed",
    "media_id": "Instagram media ID if successful"
}
```

## 📊 Logging

Sab operations ke detailed logs generate hote hain:

```
2026-07-02 08:30:15,234 - INFO - [main] - Starting AI Social Media Agent.
2026-07-02 08:30:16,456 - INFO - [generate_social_media_content] - Generating social media content using Google Gemini...
2026-07-02 08:30:18,789 - INFO - [generate_social_media_content] - Content generated successfully. Post length: 245 chars, Hashtags: 8 found
2026-07-02 08:30:19,012 - INFO - [publish_to_facebook] - Successfully published to Facebook. Post ID: 123456789
2026-07-02 08:30:20,345 - INFO - [publish_to_instagram] - Successfully published to Instagram. Media ID: 987654321
```

## ⚠️ Important Issues Fixed

### ✅ Issue 1: Instagram Image URL (CRITICAL)
**Problem:** Instagram posts ke liye image zaroori hota hai, lekin pehle code mein nahi tha.

**Solution:** 
- Ab `image_url` parameter required hai Instagram publishing mein
- Default placeholder image use hota hai testing ke liye
- Production mein apna image URL provide karo

### ✅ Issue 2: Better Error Handling
**Problem:** Pehle sirf generic error messages aate the.

**Solution:**
- Ab detailed error messages mil jate hain
- HTTP errors, timeouts, aur network issues ko separately handle karte hain
- Stack traces logs mein visible hote hain debugging ke liye

### ✅ Issue 3: Response Validation
**Problem:** Empty responses ya missing fields se code crash kar sakta tha.

**Solution:**
- Ab sab responses validate hote hain
- Empty content check hota hai
- Missing fields ke liye specific error messages

### ✅ Issue 4: Gemini API Validation
**Problem:** Empty responses se issues aate the.

**Solution:**
- Response validation add kiya
- Empty content detection
- Better error handling

## 🐛 Troubleshooting

### Issue: "GEMINI_API_KEY is not set"
**Solution:** 
1. `.env` file check karo
2. Sahi API key paste hai na check karo
3. File ko save karo aur script restart karo

### Issue: "Failed to publish to Facebook"
**Possible Causes:**
1. Invalid Facebook Page ID
2. Expired or invalid access token
3. Page ke liye insufficient permissions
4. Network connection issue

**Solution:**
1. `FACEBOOK_PAGE_ID` aur `META_ACCESS_TOKEN` verify karo
2. Token refresh karo
3. Internet connection check karo
4. Logs mein detailed error message dekho

### Issue: "Instagram image_url is required"
**Solution:**
1. Image URL provide karo
2. Image publicly accessible hona chahiye
3. Valid image URL format use karo (https://...)

### Issue: "Request timeout"
**Solution:**
1. Internet speed check karo
2. API server status check karo
3. Timeout mein kuch increase kar sakte ho (advance usage)

## 📈 Advanced Usage

### Custom Prompts

`main.py` mein `main()` function mein prompt change kar sakte ho:

```python
prompt = "Your custom prompt here for content generation"
generated_content = generate_social_media_content(prompt)
```

### Custom Image URLs

Different images har post ke liye:

```python
image_url = "https://your-domain.com/custom-image.jpg"
generated_content = generate_social_media_content(prompt, image_url=image_url)
```

### Frequency Change

`scheduler.py` mein:

```python
# Hourly
start_scheduler(interval_hours=1)

# Every 6 hours
start_scheduler(interval_hours=6)

# Every 12 hours
start_scheduler(interval_hours=12)

# Daily (default)
start_scheduler(interval_hours=24)
```

## 🔒 Security Best Practices

1. **`.env` file never commit karo** - `.gitignore` mein add karo
2. **API keys public mat karo**
3. **Access tokens regularly rotate karo**
4. **Only required permissions use karo**
5. **Logs mein sensitive data expose mat karo** (pehle se safe hai)

## 📝 Example `.env` File

```
GEMINI_API_KEY="AIzaSyD_example_key_here"
META_ACCESS_TOKEN="EAADOx0x7exampletoken"
FACEBOOK_PAGE_ID="123456789012345"
INSTAGRAM_BUSINESS_ACCOUNT_ID="987654321098765"
```

## 🤝 Support

Agar koi issue ho ya questions hon:
1. Logs carefully dekho
2. API keys verify karo
3. Network connection check karo
4. README dubara padho

## 📄 License

MIT License - Free to use aur modify karo

## ✅ Checklist Before Production

- [ ] API keys properly set hain
- [ ] `.env` file `.gitignore` mein hai
- [ ] Image URLs valid aur accessible hain
- [ ] Permissions Facebook/Instagram par set hain
- [ ] Logs regularly check karte ho
- [ ] Error handling properly tested hai

---

**Happy posting! 🚀**
