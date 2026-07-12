# Contributing to AI Social Media Agent

First off, thanks for considering contributing to AI Social Media Agent! It's people like you that make this such a great tool.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title**
* **Describe the exact steps which reproduce the problem**
* **Provide specific examples to demonstrate the steps**
* **Describe the behavior you observed after following the steps**
* **Explain which behavior you expected to see instead and why**
* **Include screenshots if possible**
* **Include your environment details** (OS, Python version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title**
* **Provide a step-by-step description of the suggested enhancement**
* **Provide specific examples to demonstrate the steps**
* **Describe the current behavior and expected behavior**
* **Explain why this enhancement would be useful**

### Pull Requests

* Fill in the required template
* Follow the Python style guide (PEP 8)
* Include appropriate test cases
* Update documentation as needed
* End all files with a newline

## Development Setup

1. Fork and clone the repository
```bash
git clone https://github.com/your-username/ai-social-media-agent.git
cd ai-social-media-agent
```

2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

3. Install development dependencies
```bash
pip install -r requirements.txt
```

4. Create a feature branch
```bash
git checkout -b feature/your-feature-name
```

## Style Guide

### Python
- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable names
- Add docstrings to all functions and classes
- Keep functions focused and reasonably sized

### Commit Messages
- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests liberally after the first line

### Documentation
- Update README.md if you add features
- Keep API documentation up to date
- Add inline comments for complex logic

## Testing

Before submitting a PR:

1. Test your changes locally:
```bash
python main.py
```

2. Check that your code doesn't break existing functionality

3. Test with different scenarios if applicable

## Security

* Never commit `.env` files or credentials
* Don't hardcode API keys or sensitive data
* Report security vulnerabilities privately to maintainers

## Questions?

Feel free to open an issue with the label `question` or check existing documentation.

---

Thank you for contributing! 🎉
