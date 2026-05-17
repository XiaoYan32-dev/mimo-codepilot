"""
Code Review Command — AI-powered code review using MiMo
"""

from rich.console import Console
from mimo_codepilot.client import MiMoClient
from mimo_codepilot.utils.formatter import (
    print_header, print_code, print_error, read_file,
    detect_language, save_output, print_info
)

console = Console()

REVIEW_PROMPTS = {
    "bugs": "Focus ONLY on bugs, logic errors, and potential runtime exceptions.",
    "security": "Focus ONLY on security vulnerabilities, injection risks, auth flaws, and unsafe patterns.",
    "performance": "Focus ONLY on performance bottlenecks, inefficient algorithms, and memory issues.",
    "style": "Focus ONLY on code style, naming conventions, readability, and best practices.",
    "all": "Provide a comprehensive review covering bugs, security, performance, and code quality.",
}

SYSTEM_PROMPT = """You are an expert code reviewer with deep knowledge of software engineering best practices.
When reviewing code:
- Be specific and actionable
- Reference line numbers when possible
- Explain WHY something is an issue
- Suggest concrete fixes with code examples
- Rate overall code quality (1-10) at the end
- Use markdown formatting for clarity
- Categorize findings as: 🔴 Critical | 🟡 Warning | 🟢 Suggestion"""


def review_command(file, code, lang, focus, output):
    """Execute code review."""
    print_header("🔍 MiMo Code Review", f"Focus: {focus.upper()}")

    # Get code content
    if file:
        try:
            source_code = read_file(file)
            language = lang if lang != "auto" else detect_language(file)
            print_info(f"Reviewing: {file} ({language})")
        except Exception as e:
            print_error(f"Cannot read file: {e}")
            return
    elif code:
        source_code = code
        language = lang if lang != "auto" else "python"
    else:
        print_error("Provide a file path or use --code to paste code directly.")
        return

    # Display code being reviewed
    console.print("\n[bold]Code to review:[/bold]")
    print_code(source_code, language)

    # Build prompt
    focus_instruction = REVIEW_PROMPTS.get(focus, REVIEW_PROMPTS["all"])
    user_prompt = f"""Please review the following {language} code.

{focus_instruction}

```{language}
{source_code}
```

Provide a structured review with clear sections."""

    # Call MiMo API
    try:
        client = MiMoClient()
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ]

        console.print("\n[bold cyan]📋 Review Results:[/bold cyan]\n")
        result = client.chat(messages)

        if output:
            save_output(f"# Code Review: {file or 'snippet'}\n\n{result}", output)

    except ValueError as e:
        print_error(str(e))
    except Exception as e:
        print_error(f"API error: {e}")
