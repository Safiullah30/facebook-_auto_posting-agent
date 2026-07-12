# Security Policy

## Reporting Security Vulnerabilities

If you discover a security vulnerability in AI Social Media Agent, please **DO NOT** open a public GitHub issue. Instead, please email your findings to the project maintainers privately.

### What to Include

- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

### Response Timeline

- Acknowledgment: Within 24 hours
- Initial assessment: Within 72 hours
- Fix and release: Within 1-2 weeks for critical issues

## Security Best Practices

### API Keys & Credentials

**NEVER:**
- ✗ Commit `.env` files to version control
- ✗ Hardcode API keys in source code
- ✗ Share credentials via email or chat
- ✗ Use user tokens for automated tasks (always use page tokens)

**ALWAYS:**
- ✓ Use `.env.example` as template without real values
- ✓ Store secrets in environment variables
- ✓ Rotate API keys regularly (monthly recommended)
- ✓ Use minimal permission scopes
- ✓ Review token permissions before deploying

### Facebook API Security

- Use **Page Access Tokens**, not User Access Tokens
- Grant only these permissions:
  - `pages_read_engagement` - Read page insights
  - `pages_manage_posts` - Create/publish posts
- Never grant:
  - `pages_manage_metadata`
  - `pages_read_users`
  - Any user_* permissions

### Gemini API Security

- API key has same permissions as your account
- Regenerate keys if compromised
- Use separate keys for dev/prod environments
- Monitor usage in [Google Cloud Console](https://console.cloud.google.com)

### Environment Setup

**Safe Setup:**
```bash
# Create .env from template
cp .env.example .env

# Add real credentials (never commit this)
# Edit .env with your actual API keys

# Verify .gitignore prevents accidents
git check-ignore .env  # Should output: .env
```

**Before Committing:**
```bash
# Check for accidental secrets
git diff --staged | grep -i "key\|token\|secret"

# Should return nothing if clean
```

## Dependency Security

### Vulnerable Packages

All dependencies are regularly checked. If a vulnerability is found:

1. We update to patched version immediately
2. A new release is published
3. All users are notified

### Reporting Dependency Issues

If you find a vulnerable package in `requirements.txt`:
1. Check latest version available
2. Report to maintainers with version info
3. Include CVSS score if available

## Deployment Security

### Production Checklist

- [ ] `.env` file created with real credentials
- [ ] `.gitignore` verified (test with `git check-ignore .env`)
- [ ] API keys rotated recently
- [ ] Facebook token has minimal permissions
- [ ] Logs directory writable and not in git
- [ ] Scheduled task/cron job configured
- [ ] Monitoring/alerting set up
- [ ] Backup of `posted_topics.json`

### Sensitive Data in Logs

- Logs may contain topic names and post content (safe)
- Logs will NOT contain API keys (code sanitizes)
- Logs will NOT contain access tokens (code sanitizes)
- Review logs before sharing for debugging

## Compliance

This project:
- ✅ Does NOT store user data
- ✅ Does NOT create user accounts
- ✅ Does NOT track users
- ✅ Only publishes public content to Facebook
- ✅ Respects API rate limits
- ✅ Follows Facebook Platform Policy
- ✅ Follows Google Gemini API Policy

## Questions?

Security questions? Please contact maintainers privately rather than via public issues.

---

*Last updated: 2026-07-12*
