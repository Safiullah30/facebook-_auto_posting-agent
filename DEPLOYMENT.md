# Deployment Guide

Production environment par project deploy karne ke liye step-by-step guide.

## Prerequisites

- Python 3.8+
- Windows Server / Linux VPS / any hosting
- Facebook Business Account with API access
- Google Gemini API key with billing setup
- Git installed

## Step 1: Clone and Setup

```bash
# Clone repository
git clone https://github.com/yourusername/ai-social-media-agent.git
cd ai-social-media-agent

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Step 2: Environment Configuration

```bash
# Copy template
cp .env.example .env

# Edit with your credentials (use editor of choice)
nano .env  # or vim, code, etc
```

**Required variables:**
```
GEMINI_API_KEY=sk-...
FACEBOOK_ACCESS_TOKEN=...
FACEBOOK_PAGE_ID=...
IMAGE_GENERATOR_PROVIDER=placeholder
LOG_LEVEL=INFO
```

**Verify configuration:**
```bash
python -c "from config import load_config; c = load_config(); print('✓ Config OK')"
```

## Step 3: Test Run

```bash
# One-time test
python main.py

# Check for:
# - "WORKFLOW SUCCESSFUL" in output
# - Facebook post created
# - No errors in logs
```

## Step 4: Schedule Daily Posts

### Windows - Task Scheduler

1. Open Task Scheduler
2. Create Basic Task:
   - Name: "AI Social Media Agent"
   - Trigger: Daily at 9:00 AM
   - Action: Start program
   - Program: `C:\path\to\python.exe`
   - Arguments: `main.py`
   - Start in: `C:\path\to\project`

3. Configure with highest privileges

### Linux/Mac - Cron

```bash
# Edit crontab
crontab -e

# Add daily 9 AM execution
0 9 * * * cd /path/to/project && /path/to/venv/bin/python main.py >> /path/to/logs/cron.log 2>&1
```

Create logs directory:
```bash
mkdir -p /path/to/project/logs
```

## Step 5: Monitoring

### View Logs

**Windows:**
```powershell
Get-Content logs/latest.log -Tail 50
```

**Linux/Mac:**
```bash
tail -f logs/latest.log
```

### Key Metrics to Monitor

- Daily workflow execution count
- Success/failure rate
- API response times
- Facebook post reach

### Set Up Alerts

Monitor for these error patterns:
- `WORKFLOW FAILED` - Immediate investigation needed
- `Rate limit exceeded` - May need API upgrade
- `Authentication error` - Token expired, needs refresh

## Step 6: Maintenance

### Weekly

- [ ] Check logs for errors
- [ ] Monitor API usage (Gemini & Facebook)
- [ ] Verify posts on Facebook page

### Monthly

- [ ] Rotate API keys
- [ ] Update Python dependencies: `pip list --outdated`
- [ ] Backup `posted_topics.json`
- [ ] Review and update fallback topics if needed

### Quarterly

- [ ] Full security audit
- [ ] Review and update dependencies
- [ ] Performance optimization check

## Troubleshooting

### Issue: "No module named 'google.generativeai'"

```bash
# Reinstall in virtual environment
pip install --force-reinstall google-generativeai
```

### Issue: Facebook 403 Permission Error

- Verify token has `pages_manage_posts` permission
- Generate new token from Facebook Developer console
- Check token hasn't expired (typically 60 days)

### Issue: Gemini Quota Exceeded

- Free tier limited: ~15 requests/min
- Upgrade to paid plan or:
  - Reduce scheduling frequency
  - Accept fallback content

### Issue: Posts not appearing

1. Check Facebook page privacy settings
2. Verify page access token valid
3. Check application is installed on page
4. Review Facebook logs for errors

## Backup Strategy

### Critical Files

```bash
# Backup posted_topics.json (state file)
cp posted_topics.json posted_topics.json.backup.$(date +%Y%m%d)

# Backup environment config (secrets excluded)
cp .env.example .env.production.example
```

### Restore from Backup

```bash
# Restore state file
cp posted_topics.json.backup.20260712 posted_topics.json

# Environment variables need manual re-entry from secure storage
```

## Scaling

### Multi-Page Setup

To post to multiple Facebook pages:

1. Create separate project instances
2. Or modify orchestrator.py to loop through multiple pages
3. Each needs separate `posted_topics.json`

### Load Balancing

For high-traffic content:
- Use multiple image generation providers
- Distribute requests across multiple API keys
- Consider containerization (Docker)

## Docker Deployment (Optional)

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "main.py"]
```

### docker-compose.yml

```yaml
version: '3.8'
services:
  agent:
    build: .
    environment:
      GEMINI_API_KEY: ${GEMINI_API_KEY}
      FACEBOOK_ACCESS_TOKEN: ${FACEBOOK_ACCESS_TOKEN}
      FACEBOOK_PAGE_ID: ${FACEBOOK_PAGE_ID}
    restart: always
    volumes:
      - ./logs:/app/logs
      - ./posted_topics.json:/app/posted_topics.json
```

### Run with Docker

```bash
# Build image
docker build -t ai-agent .

# Run container
docker run -d \
  -e GEMINI_API_KEY=your_key \
  -e FACEBOOK_ACCESS_TOKEN=your_token \
  -e FACEBOOK_PAGE_ID=your_id \
  --name ai-agent \
  ai-agent
```

## Support & Troubleshooting

- Check [README.md](README.md) for basic setup
- Check [SECURITY.md](SECURITY.md) for security concerns
- Open GitHub issue for bugs
- See [CONTRIBUTING.md](CONTRIBUTING.md) for development

---

**Deployment Checklist:**
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] .env configured with real credentials
- [ ] Test run successful
- [ ] Scheduler configured
- [ ] Monitoring set up
- [ ] Backup strategy implemented
- [ ] Logs directory accessible

Happy deploying! 🚀
