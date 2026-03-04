# 🧠 gitwise

> **AI-powered commit messages, instantly.** Stop writing "fix stuff" — let AI craft meaningful, professional commit messages from your staged changes.

[![PyPI version](https://img.shields.io/pypi/v/gitwise.svg)](https://pypi.org/project/gitwise/)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

---

## 🎬 Demo

```
$ git add .
$ gitwise

✨ Suggested commit message:

  feat(auth): add JWT refresh token rotation with expiry validation

  - Implement sliding window refresh token strategy
  - Add token blacklist to prevent reuse after logout
  - Include unit tests for edge cases

▶ Use this message? [Y/n]:
```

---

## ✨ Features

- 🔍 **Reads your staged diff** — understands exactly what changed
- 💬 **Generates meaningful messages** — no more vague "fix bug" commits
- 🎨 **Multiple styles** — conventional commits, emoji, or simple
- 📋 **Auto-copies to clipboard** — paste directly into your git workflow
- 🤖 **Supports multiple LLMs** — OpenAI, Anthropic Claude, or local Ollama
- ⚡ **One command** — just run `gitwise` after `git add`

---

## 📦 Installation

**From PyPI (Coming Soon):**
```bash
pip install gitwise
```

**From Source (Current):**
```bash
git clone https://github.com/Likhith-D-K/Gitwise-AI-powered-commit-messages.git
cd Gitwise-AI-powered-commit-messages
pip install -e .
```

Then set your API key:

```bash
export OPENAI_API_KEY=your_key_here
# or
export ANTHROPIC_API_KEY=your_key_here
```

---

## 🚀 Usage

```bash
# Basic usage — generates a commit message from staged changes
gitwise

# Choose a commit style
gitwise --style conventional   # feat(scope): description
gitwise --style emoji          # ✨ Add new feature
gitwise --style simple         # Add login page with validation

# Preview without committing
gitwise --dry-run

# Auto-commit with the generated message (no prompt)
gitwise --auto
```

---

## 🎨 Commit Styles

| Style | Example Output |
|-------|---------------|
| `conventional` | `feat(auth): add OAuth2 login with Google provider` |
| `emoji` | `✨ Add Google OAuth2 login support` |
| `simple` | `Add Google OAuth2 login to authentication module` |

---

## ⚙️ Configuration

Create a `~/.gitwise.toml` file to set your preferences:

```toml
[defaults]
style = "conventional"    # conventional | emoji | simple
provider = "openai"       # openai | anthropic | ollama
auto_copy = true          # auto-copy message to clipboard

[openai]
model = "gpt-4o-mini"

[anthropic]
model = "claude-haiku-4-5"

[ollama]
model = "llama3"
host = "http://localhost:11434"
```

---

## 🛠️ Local LLM Support (Ollama)

Want to run fully **offline with no API costs**?

```bash
# Install Ollama (https://ollama.com)
ollama pull llama3

# Tell gitwise to use it
gitwise --provider ollama
```

---

## 🗺️ Roadmap

- [x] Basic commit message generation
- [x] Multiple commit styles
- [x] OpenAI + Anthropic support
- [x] Ollama / local LLM support
- [x] `pre-commit` hook integration
- [ ] VS Code extension
- [ ] GitHub Actions bot

---

## 🤝 Contributing

Contributions are welcome! Please check out our [Contributing Guide](CONTRIBUTING.md).

```bash
# Clone the repo
git clone https://github.com/Likhith-D-K/Gitwise-AI-powered-commit-messages.git
cd gitwise

# Install in dev mode
pip install -e ".[dev]"

# Run tests
pytest
```

---

## 📄 License

MIT © (https://github.com/Likhith-D-K/)

---

<p align="center">
  <sub>Built with ❤️ and too many bad commit messages.</sub>
</p>
