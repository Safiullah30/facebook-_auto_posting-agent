# AI Social Media Agent - Educational Content Automation

[![GitHub](https://img.shields.io/badge/GitHub-facebook--auto--posting--agent-blue?logo=github)](https://github.com/Safiullah30/facebook-_auto_posting-agent)
[![Python](https://img.shields.io/badge/Python-3.8%2B-brightgreen)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## 🎯 Overview

**AI Social Media Agent** is an intelligent automation system that generates unique, educational AI content and publishes it daily to Facebook. The system uses **10 different teaching approaches** to explain the same topic from multiple perspectives, ensuring your audience never sees repetitive content.

### Key Innovation: Teaching Approaches
Instead of posting the same content repeatedly, our **EducatorAgent** automatically rotates through 10 diverse teaching methodologies:
- **Storytelling** - Historical narratives
- **Analogy** - Real-world comparisons
- **Beginner Friendly** - Simple, accessible explanations
- **Technical Deep-Dive** - Architecture and internals
- **Real-World Impact** - Practical applications
- **Evolution** - History and future possibilities
- **Comparison** - Differences from related concepts
- **Problem Solving** - Problems solved and why it matters
- **Visual Thinking** - Mental images and diagrams
- **Interactive Learning** - Engaging questions and reflection

Result: **Same topic posted 10 different ways** = No repetition, constant variety! ✨

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **🤖 AI Content Generation** | Uses DeepSeek API (OpenAI-compatible) for educational post generation |
| **🔄 Teaching Rotation** | Automatically cycles through 10 unique teaching approaches |
| **📱 Multi-Agent Architecture** | Specialized agents for research, writing, images, review, and publishing |
| **🎨 Smart Image Generation** | Auto-generates relevant images for each post |
| **✅ Quality Review System** | Automatic content validation before publishing |
| **📅 Scheduled Publishing** | Daily automated posting to Facebook |
| **🛡️ Fallback System** | Works without API using pre-built content library |
| **📊 Comprehensive Logging** | Track every step of the workflow |
| **🔒 Secure Configuration** | Environment-based API key management |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- DeepSeek API key ([Get it here](https://platform.deepseek.com))
- Facebook Access Token
- Facebook Page ID

### Installation (5 minutes)

```bash
# 1. Clone the repository
git clone https://github.com/Safiullah30/facebook-_auto_posting-agent.git
cd facebook-_auto_posting-agent

# 2. Create virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 3. Install dependencies
pip install requests python-dotenv

# 4. Configure environment
cp .env.example .env
# Edit .env with your API keys
```

### Configuration (.env)

```bash
# DeepSeek API (Required)
DEEPSEEK_API_KEY="sk-your-deepseek-api-key-here"

# Facebook Configuration (Required)
FACEBOOK_ACCESS_TOKEN="your-facebook-token-here"
FACEBOOK_PAGE_ID="your-page-id-here"

# Image Generation (Optional)
IMAGE_GENERATOR_PROVIDER="placeholder"  # or "openai", "together_ai"
IMAGE_API_KEY="optional-image-api-key"

# Logging (Optional)
LOG_LEVEL="INFO"  # DEBUG, INFO, WARNING, ERROR
```

---

## 🎓 Teaching Approaches Explained

### Why 10 Approaches?

When posting about **Machine Learning** multiple times, each approach teaches a different aspect:

| Day | Approach | Content Style | Example |
|-----|----------|---------------|---------|
| 1 | Storytelling | Historical narrative | "1952: Arthur Samuel's checklist program..." |
| 5 | Analogy | Real-world comparison | "ML is like learning to cook..." |
| 10 | Technical | Architecture details | "Gradient descent optimization explains..." |
| 15 | Real-World | Business applications | "Netflix uses ML for recommendations..." |
| 20 | Evolution | Timeline and future | "From 1956 to 2025: The ML journey..." |

---

## 📋 How It Works

### Workflow Pipeline

```
START
  ↓
[Research Agent] → Selects AI topic (40+ available)
  ↓
[Educator Agent] → Picks teaching approach (10 approaches)
  ↓
[Writer Agent] → Generates unique educational post
  ↓
[Image Prompt Agent] → Creates image description
  ↓
[Reviewer Agent] → Quality assurance checks
  ↓
[Image Generator] → Creates visual content
  ↓
[Facebook Publisher] → Posts to page ✅
```

### Topic Management

- **40+ predefined topics** covering AI/ML fundamentals, advanced concepts, applications, and ethics
- **Automatic rotation** prevents duplicate posts
- **Smart fallback** if API fails
- **Teaching approach tracking** ensures variety even when same topic repeats

---

## 💻 Usage

### Option 1: Generate Single Post

```bash
python main.py
```

Generates one educational post and publishes immediately to Facebook.

**Output Example:**
```
🤖 Post Generated Successfully!
   Topic: Machine Learning Fundamentals
   Teaching Approach: ANALOGY
   Word Count: 156 words
   Emojis: 8
   Facebook Post ID: 123456789
```

### Option 2: Run Demonstration

```bash
python simple_demo.py
```

Shows all 10 teaching approaches without making API calls (perfect for testing).

### Option 3: Test Post Generation

```bash
python test_post_generation.py
```

Generates 3 sample posts showing approach rotation in action.

---

## 🛠️ Architecture

### Project Structure

```
facebook-_auto_posting-agent/
├── main.py                          # Entry point
├── orchestrator.py                  # Workflow coordinator
├── config.py                        # Configuration management
├── state_manager.py                 # Topic tracking
│
├── agents/
│   ├── educator_agent.py           # ✨ NEW: Teaching approach selector
│   ├── research_agent.py           # Topic selection
│   ├── writer_agent.py             # Post generation
│   ├── image_prompt_agent.py       # Image description
│   └── reviewer_agent.py           # Quality checks
│
├── services/
│   ├── deepseek_client.py          # ✨ NEW: DeepSeek API integration
│   ├── image_generator.py          # Image creation
│   └── __init__.py
│
├── publisher/
│   └── facebook_publisher.py       # Facebook posting
│
├── .env.example                     # Configuration template
├── .env                            # Your secrets (git ignored)
├── TEACHING_APPROACHES.md          # Detailed approach documentation
└── README.md                        # This file
```

### Multi-Agent System

| Agent | Responsibility | Input | Output |
|-------|-----------------|-------|--------|
| **ResearchAgent** | Find unique AI topics | Previous topics | New topic |
| **EducatorAgent** | Select teaching angle | Topic | Approach (1 of 10) |
| **WriterAgent** | Generate post content | Topic + Approach | Educational post |
| **ImagePromptAgent** | Create image description | Post content | Image prompt |
| **ReviewerAgent** | Quality assurance | All content | Approval/rejection |
| **ImageGenerator** | Create visual | Image prompt | Image URL |
| **FacebookPublisher** | Publish to platform | Post + Image | Post ID |

---

## 🔑 Environment Variables

| Variable | Purpose | Required | Example |
|----------|---------|----------|---------|
| `DEEPSEEK_API_KEY` | API authentication | ✅ Yes | `sk-...` |
| `FACEBOOK_ACCESS_TOKEN` | Facebook authentication | ✅ Yes | `EAAJ...` |
| `FACEBOOK_PAGE_ID` | Target Facebook page | ✅ Yes | `123456789` |
| `IMAGE_GENERATOR_PROVIDER` | Image service | ❌ No | `placeholder` |
| `IMAGE_API_KEY` | Image API key | ❌ No | Depends on provider |
| `LOG_LEVEL` | Logging verbosity | ❌ No | `INFO` |

---

## 📚 API Keys Setup

### DeepSeek API

1. Visit: https://platform.deepseek.com
2. Sign up or log in
3. Navigate to API Keys section
4. Create new API key
5. Copy and paste into `.env`

```bash
DEEPSEEK_API_KEY="sk-your-generated-key"
```

### Facebook Access Token

1. Visit: https://developers.facebook.com
2. Create or select your app
3. Add Instagram Graph API product
4. Generate long-lived access token
5. Add page subscription permissions
6. Copy token to `.env`

```bash
FACEBOOK_ACCESS_TOKEN="EAAJ..."
FACEBOOK_PAGE_ID="your-page-id"
```

---

## ✅ Testing

### Verify Setup

```bash
# Test 1: Check configuration
python -c "from config import load_config; config = load_config(); print('✅ Config loaded')"

# Test 2: Run demo (no API calls)
python simple_demo.py

# Test 3: Generate sample posts
python test_post_generation.py
```

### Expected Output

```
✅ Configuration loaded successfully
✅ DeepSeek client initialized
✅ All agents ready
✅ 10 teaching approaches available
```

---

## 🐛 Troubleshooting

### Error: "DEEPSEEK_API_KEY is not set"

**Cause:** API key missing from `.env`

**Solution:**
1. Copy `.env.example` to `.env`
2. Add your DeepSeek API key
3. Save and restart script

```bash
DEEPSEEK_API_KEY="sk-your-actual-key-here"
```

### Error: "Failed to generate post"

**Cause:** DeepSeek API error or quota exceeded

**Solution:**
- Check API key validity
- Verify DeepSeek quota
- Check internet connection
- Review logs for details

---

## 📅 Scheduling & Automation

### Daily Automated Publishing

Set up a cron job or task scheduler to run daily:

**Windows (Task Scheduler):**
```
1. Open Task Scheduler
2. Create Basic Task → "AI Social Media Agent"
3. Trigger: Daily at 9:00 AM
4. Action: python "C:\path\to\main.py"
```

**macOS/Linux (Crontab):**
```bash
# Edit crontab
crontab -e

# Add this line to run daily at 9:00 AM
0 9 * * * cd /path/to/project && python main.py
```

---

## 🚀 Production Deployment

### Before Going Live

- [ ] Test with real DeepSeek API key (not placeholder)
- [ ] Verify Facebook access token and permissions
- [ ] Test full workflow end-to-end
- [ ] Monitor logs for 24 hours
- [ ] Set up log rotation to prevent disk space issues
- [ ] Configure email alerts for failures

### Performance Considerations

- **API calls:** ~3-5 requests per post (research, writing, review)
- **Processing time:** 30-60 seconds per post
- **Rate limits:** DeepSeek API has rate limits (check documentation)
- **Facebook limits:** No hard limit for page posts, but avoid spam patterns

### Monitoring

Check logs regularly:
```bash
tail -f logs/ai_social_media_agent.log  # macOS/Linux
Get-Content logs\ai_social_media_agent.log -Wait  # Windows PowerShell
```

---

## 📊 Understanding the Teaching Approaches

### Detailed Approach Descriptions

See **[TEACHING_APPROACHES.md](TEACHING_APPROACHES.md)** for:
- Complete explanation of all 10 approaches
- Real examples for each approach
- When to use each approach
- How to extend with custom approaches

### Rotation Strategy

The system ensures variety by:
1. **Tracking last 5 approaches** used for each topic
2. **Preventing repetition** within 5 posts
3. **Auto-rotating** through 10 available approaches
4. **Falling back gracefully** if all approaches exhausted

---

## 🔄 How Posts Stay Fresh

### Same Topic, Different Content

```
Day 1:  "Machine Learning" → STORYTELLING
        "Back in 1952, Arthur Samuel wondered..."

Day 5:  "Machine Learning" → ANALOGY
        "Learning ML is like learning to cook..."

Day 10: "Machine Learning" → TECHNICAL
        "Gradient descent updates weights via..."
```

**Result:** Users learn the same concept from multiple angles, never feeling repetitive content!

---

## 🛡️ Error Handling & Fallbacks

### Graceful Degradation

| Component | Failure | Fallback |
|-----------|---------|----------|
| **DeepSeek API** | Down/Quota exceeded | Pre-built topic & content |
| **Image Generation** | Failed | Skip image (text-only post) |
| **Facebook Publishing** | Network error | Retry with exponential backoff |
| **Topic Generation** | All topics used | Repeat topic with new approach |

### Retry Logic

- **Automatic retries:** 3 attempts with exponential backoff
- **Retry delays:** 1s → 2s → 4s
- **Permanent failures:** Logged with full error details

---

## 🔐 Security & Best Practices

### Credential Management

✅ **DO:**
- Store API keys in `.env` file only
- Use environment variables in production
- Rotate tokens regularly
- Use `.gitignore` to exclude `.env`

❌ **DON'T:**
- Hardcode API keys in source code
- Commit `.env` file to Git
- Share credentials via chat or email
- Use same token across environments

### API Usage

- Monitor DeepSeek API usage and costs
- Implement rate limiting if needed
- Log all API calls for audit trails
- Set up alerts for unusual activity

---

## 📈 Customization

### Change Teaching Approaches

Edit `agents/educator_agent.py`:

```python
TEACHING_APPROACHES = [
    {
        "name": "your_approach",
        "description": "How this approach works",
        "prompt_hint": "LLM hint for structuring content"
    },
    # ... more approaches
]
```

### Add Custom Topics

Edit `agents/research_agent.py` FALLBACK_TOPICS list:

```python
FALLBACK_TOPICS = [
    "Your custom AI topic 1",
    "Your custom AI topic 2",
    # ... more topics
]
```

### Modify Post Format

Edit post generation in `agents/writer_agent.py`:

```python
prompt = (
    f"Create a post about: '{topic}'\n"
    f"Teaching approach: {approach}\n"
    f"Your custom requirements here..."
)
```

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:

- [ ] More teaching approaches
- [ ] Support for Instagram, Twitter, LinkedIn
- [ ] Image generation improvements
- [ ] Performance optimizations
- [ ] Better error recovery
- [ ] Unit tests and CI/CD

**Process:**
1. Fork the repository
2. Create feature branch: `git checkout -b feature/your-feature`
3. Make changes and test thoroughly
4. Commit with clear messages
5. Push to GitHub and create Pull Request

---

## 📝 Recent Changes

### v2.0 - EducatorAgent & DeepSeek Migration (Current)

✨ **New Features:**
- Added EducatorAgent with 10 teaching approaches
- Migrated from Gemini to DeepSeek API
- Automatic approach rotation system
- Enhanced quality review system

🔧 **Improvements:**
- Better error handling and logging
- Cleaner agent architecture
- Comprehensive documentation
- Improved test coverage

---

## 📚 Resources

| Resource | Link |
|----------|------|
| **DeepSeek API** | https://platform.deepseek.com |
| **Facebook Developers** | https://developers.facebook.com |
| **Python Docs** | https://docs.python.org/3/ |
| **Project GitHub** | https://github.com/Safiullah30/facebook-_auto_posting-agent |

---

## ❓ FAQ

**Q: Can I use this for Instagram?**
A: Current version supports Facebook only. Instagram support is on the roadmap.

**Q: What if I want different topics?**
A: Edit the FALLBACK_TOPICS in `research_agent.py` or use the dynamic topic generation with your custom prompt.

**Q: How often should I post?**
A: Daily is recommended. You can adjust frequency in the scheduler configuration.

**Q: What happens if the API is down?**
A: System automatically uses fallback content to ensure posts go out on schedule.

**Q: Can I modify the teaching approaches?**
A: Yes! Edit `educator_agent.py` TEACHING_APPROACHES list to add or modify approaches.

**Q: How do I track what was posted?**
A: Check `posted_topics.json` for list of all topics, and Facebook for published posts.

---

## 📞 Support

### Getting Help

1. **Check logs:** Most issues are explained in detailed logs
2. **Read troubleshooting:** See section above
3. **Verify configuration:** Double-check `.env` file
4. **Review documentation:** See TEACHING_APPROACHES.md

### Reporting Issues

Include:
- Error message from logs
- `.env` configuration (without secrets)
- Steps to reproduce
- Expected vs actual behavior

---

## 📄 License

MIT License - Free to use, modify, and distribute.

See [LICENSE](LICENSE) for full details.

---

## ✅ Success Checklist

Before deploying to production:

- [ ] DeepSeek API key is valid and has quota
- [ ] Facebook token is valid and not expired
- [ ] Facebook page has necessary permissions
- [ ] `.env` file is in `.gitignore`
- [ ] Test workflow completes successfully
- [ ] Logs are being generated correctly
- [ ] Scheduler is properly configured
- [ ] Email/alerts configured for failures
- [ ] Backup plan if posts fail

---

## 🎉 Getting Started Now

```bash
# 1. Clone repo
git clone https://github.com/Safiullah30/facebook-_auto_posting-agent.git

# 2. Setup environment
cd facebook-_auto_posting-agent
python -m venv venv
venv\Scripts\activate  # or: source venv/bin/activate

# 3. Install dependencies
pip install requests python-dotenv

# 4. Configure
cp .env.example .env
# Edit .env with your API keys

# 5. Test
python simple_demo.py

# 6. Generate first post
python main.py

# 7. Schedule (optional)
# Set up cron or Task Scheduler for daily runs
```

---

## 🙏 Acknowledgments

Built with:
- **DeepSeek API** - For powerful AI content generation
- **Meta Graph API** - For Facebook integration
- **Python** - Amazing open-source community

---

**Questions? Visit:** https://github.com/Safiullah30/facebook-_auto_posting-agent/issues

**Happy automating! 🚀**


