# 🤖 MiMo CodePilot

> AI-powered code helper CLI — Review, explain, and generate code using **Xiaomi MiMo API**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Powered by MiMo](https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo-orange)](https://mimo.xiaomi.com)
[![CI](https://github.com/yourusername/mimo-codepilot/actions/workflows/ci.yml/badge.svg)](https://github.com/yourusername/mimo-codepilot/actions)

MiMo CodePilot is an open-source command-line tool that brings **AI-powered coding assistance** directly to your terminal. Powered by [Xiaomi MiMo API](https://platform.xiaomimimo.com), it helps developers write better code faster with:

- 🔍 **Code Review** — Catch bugs, security flaws & performance issues
- 💡 **Code Explainer** — Understand any code in plain language  
- ✨ **Code Generator** — Generate production-ready code from descriptions
- 💬 **AI Chat** — Interactive coding assistant session

---

## ✨ Features

| Command | What it does |
|---------|-------------|
| `mimo review` | AI code review: bugs, security, performance, style |
| `mimo explain` | Explain code for beginner/intermediate/expert levels |
| `mimo generate` | Generate code from natural language description |
| `mimo chat` | Interactive coding assistant with context support |
| `mimo models` | List available MiMo models |

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repo
git clone https://github.com/yourusername/mimo-codepilot.git
cd mimo-codepilot

# Install in development mode
pip install -e .

# Or install directly from GitHub
pip install git+https://github.com/yourusername/mimo-codepilot.git
```

### 2. Get Your API Key

1. Go to [platform.xiaomimimo.com](https://platform.xiaomimimo.com)
2. Sign up or log in with your Xiaomi account
3. Navigate to API Keys and create a new key

> 🎁 **Free tokens available!** Apply for the [MiMo 100T Creator Program](https://100t.xiaomimimo.com) to get free API credits.

### 3. Configure

```bash
# Set your API key
export MIMO_API_KEY=your_api_key_here

# Or create a .env file
cp .env.example .env
# Edit .env and add your key
```

### 4. Run

```bash
mimo --help
```

---

## 📖 Usage

### 🔍 Code Review

Review a file for all issues:
```bash
mimo review app.py
```

Focus on specific areas:
```bash
# Security vulnerabilities only
mimo review app.py --focus security

# Performance issues only
mimo review app.py --focus performance

# Style and best practices
mimo review app.py --focus style

# Review inline code
mimo review --code "def login(u, p): return u == 'admin' and p == '1234'" --lang python
```

Save review to file:
```bash
mimo review app.py --output review_report.md
```

### 💡 Explain Code

Explain a file at different levels:
```bash
# Default (intermediate level)
mimo explain complex_algo.py

# Beginner-friendly explanation
mimo explain complex_algo.py --level beginner

# Expert concise explanation
mimo explain complex_algo.py --level expert

# Explain inline code
mimo explain --code "lambda x: reduce(lambda a,b: a*b, range(1,x+1))" --level beginner

# Get explanation in Indonesian
mimo explain app.py --lang id
```

### ✨ Generate Code

Generate from natural language:
```bash
# Python function
mimo generate "binary search tree with insert, delete, and search"

# Production-ready with full docs
mimo generate "JWT authentication middleware for FastAPI" --lang python --style production

# TypeScript/React
mimo generate "custom hook for infinite scroll pagination" --lang typescript

# Save to file directly
mimo generate "SQLite database manager class" --output db_manager.py

# Other languages
mimo generate "concurrent HTTP request handler" --lang go --style documented
```

### 💬 Interactive Chat

Start a coding session:
```bash
# Basic chat
mimo chat

# With file context (MiMo reads your file before chatting)
mimo chat --context myproject.py

# Use a specific model
mimo chat --model MiMo-7B-SFT
```

Chat commands:
| Command | Action |
|---------|--------|
| `/help` | Show available commands |
| `/clear` | Clear conversation history |
| `/context` | Show loaded context file |
| `/model` | Show current model |
| `/exit` | Exit chat |

### 📋 List Models

```bash
mimo models
```

---

## 🎯 Demo

Try the interactive demo to see all features:

```bash
python examples/demo.py
```

Or review the included buggy sample file:

```bash
# Full review
mimo review examples/sample_buggy.py

# Security-focused — spot the SQL injection and hardcoded secrets!
mimo review examples/sample_buggy.py --focus security
```

---

## ⚙️ Configuration

All configuration via environment variables or `.env` file:

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `MIMO_API_KEY` | ✅ Yes | — | Your MiMo API key |
| `MIMO_MODEL` | No | `MiMo-7B-RL` | Default model to use |
| `MIMO_BASE_URL` | No | `https://api.xiaomimimo.com/v1` | API base URL |

---

## 🤖 Available Models

| Model | Type | Best For |
|-------|------|----------|
| `MiMo-7B-RL` | Reasoning | Code review, debugging, complex logic |
| `MiMo-VL-7B-RL` | Multimodal | Code + image understanding |
| `MiMo-7B-SFT` | Instruction | Fast code generation, quick answers |

---

## 🔧 Integration with Dev Tools

MiMo CodePilot uses the **OpenAI-compatible MiMo API**, which means you can also use the same API key with:

- **Claude Code** — Set MiMo as an alternative provider
- **Cursor** — Configure MiMo as custom OpenAI-compatible endpoint
- **Continue.dev** — Add MiMo as a custom LLM provider
- **Any OpenAI SDK** — Just change `base_url`

```python
from openai import OpenAI

client = OpenAI(
    api_key="your_mimo_api_key",
    base_url="https://api.xiaomimimo.com/v1"
)
```

---

## 🛠️ Development

### Setup

```bash
git clone https://github.com/yourusername/mimo-codepilot.git
cd mimo-codepilot
pip install -e ".[dev]"
```

### Run Tests

```bash
pytest tests/ -v
```

### Code Quality

```bash
black mimo_codepilot/     # Format
ruff check mimo_codepilot/ # Lint
mypy mimo_codepilot/      # Type check
```

### Project Structure

```
mimo-codepilot/
├── mimo_codepilot/
│   ├── cli.py              # CLI entry point (Click)
│   ├── client.py           # MiMo API client (OpenAI-compatible)
│   ├── commands/
│   │   ├── review.py       # Code review command
│   │   ├── explain.py      # Code explanation command
│   │   ├── generate.py     # Code generation command
│   │   └── chat.py         # Interactive chat command
│   └── utils/
│       └── formatter.py    # Rich terminal formatting
├── tests/                  # Unit tests
├── examples/               # Demo files
│   ├── sample_buggy.py     # Sample buggy code for review demo
│   └── demo.py             # Interactive feature demo
├── docs/                   # Documentation
├── .github/workflows/      # CI/CD with GitHub Actions
├── pyproject.toml          # Package config
└── .env.example            # Environment template
```

---

## 📚 Documentation

- [Getting Started](docs/getting-started.md)
- [Commands Reference](docs/commands.md)
- [Configuration Guide](docs/configuration.md)

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'feat: add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- [Xiaomi MiMo](https://mimo.xiaomi.com) — for providing the AI API
- [Click](https://click.palletsprojects.com) — CLI framework
- [Rich](https://rich.readthedocs.io) — beautiful terminal output
- [OpenAI Python SDK](https://github.com/openai/openai-python) — API client

---

<div align="center">
  <sub>Built with ❤️ using <a href="https://mimo.xiaomi.com">Xiaomi MiMo API</a></sub>
</div>
