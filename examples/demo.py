"""
MiMo CodePilot — Demo Script
Shows all major features of the tool

Run this file directly or use as reference:
  python examples/demo.py
"""

import subprocess
import sys


def run_command(cmd: str, description: str):
    print(f"\n{'='*60}")
    print(f"DEMO: {description}")
    print(f"Command: {cmd}")
    print('='*60)
    subprocess.run(cmd, shell=True)


def main():
    print("""
╔══════════════════════════════════════════════════════╗
║         MiMo CodePilot — Feature Demo                ║
║  Powered by Xiaomi MiMo AI API                       ║
╚══════════════════════════════════════════════════════╝

Prerequisites:
  1. Install: pip install -e .
  2. Set API key: export MIMO_API_KEY=your_key_here
  
Get your API key at: https://platform.xiaomimimo.com
Apply for free tokens: https://100t.xiaomimimo.com
""")

    demos = [
        # List available models
        ("mimo models",
         "List all available MiMo models"),

        # Code review - all issues
        ("mimo review examples/sample_buggy.py",
         "Full code review of buggy Python file"),

        # Code review - security focus
        ("mimo review examples/sample_buggy.py --focus security",
         "Security-focused code review"),

        # Code review - performance focus
        ("mimo review examples/sample_buggy.py --focus performance",
         "Performance-focused code review"),

        # Explain code
        ('mimo explain --code "def fib(n): return n if n<2 else fib(n-1)+fib(n-2)" --level beginner',
         "Explain recursive Fibonacci (beginner level)"),

        # Generate code - Python
        ('mimo generate "async REST API with FastAPI for user CRUD with JWT auth" --lang python --style production',
         "Generate production-ready FastAPI code"),

        # Generate code - TypeScript
        ('mimo generate "React hook for debounced search input" --lang typescript --style documented',
         "Generate TypeScript React hook"),

        # Generate and save to file
        ('mimo generate "binary search tree in Python" --output bst.py',
         "Generate code and save to file"),
    ]

    for cmd, desc in demos:
        answer = input(f"\nRun demo: '{desc}'? (y/n/q): ").strip().lower()
        if answer == 'q':
            print("Demo ended.")
            break
        if answer == 'y':
            run_command(cmd, desc)

    print("\n✅ Demo complete! Start the interactive chat with: mimo chat")


if __name__ == "__main__":
    main()
