# Getting Started with MiMo CodePilot

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- A Xiaomi MiMo API key ([get one here](https://platform.xiaomimimo.com))

## Installation

### Option 1: Install from GitHub (Recommended)

```bash
pip install git+https://github.com/yourusername/mimo-codepilot.git
```

### Option 2: Clone and Install Locally

```bash
git clone https://github.com/yourusername/mimo-codepilot.git
cd mimo-codepilot
pip install -e .
```

### Option 3: Using a Virtual Environment (Best Practice)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
```

## Setting Up Your API Key

### Method 1: Environment Variable

```bash
# Linux/macOS
export MIMO_API_KEY=your_api_key_here

# Windows (Command Prompt)
set MIMO_API_KEY=your_api_key_here

# Windows (PowerShell)
$env:MIMO_API_KEY="your_api_key_here"
```

### Method 2: .env File (Recommended for Development)

```bash
cp .env.example .env
```

Edit `.env`:
```
MIMO_API_KEY=your_api_key_here
MIMO_MODEL=MiMo-7B-RL
```

The tool automatically loads `.env` files in the current directory.

## Verify Installation

```bash
mimo --version
mimo models
```

## Your First Commands

```bash
# Review a Python file
mimo review myfile.py

# Generate a simple function
mimo generate "factorial function in Python"

# Start a chat session
mimo chat
```

## Getting Free API Credits

Apply for the [MiMo 100T Creator Incentive Program](https://100t.xiaomimimo.com):
- 100 Trillion tokens being distributed for free
- Open to developers, teams, and companies worldwide
- Apply with your GitHub project for higher credit tiers
