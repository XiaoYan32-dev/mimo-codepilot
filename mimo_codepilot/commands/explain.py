"""
Explain Command — AI code explanation using MiMo
"""

from rich.console import Console
from mimo_codepilot.client import MiMoClient
from mimo_codepilot.utils.formatter import (
    print_header, print_code, print_error, read_file,
    detect_language, print_info
)

console = Console()

LEVEL_INSTRUCTIONS = {
    "beginner": "Explain as if to someone new to programming. Use simple analogies, avoid jargon, and be very detailed.",
    "intermediate": "Explain clearly with technical details. Assume basic programming knowledge but explain patterns and concepts.",
    "expert": "Be concise and technical. Focus on architecture decisions, complexity, and non-obvious behaviors.",
}

LANG_INSTRUCTIONS = {
    "en": "Respond in English.",
    "id": "Jawab dalam Bahasa Indonesia yang jelas dan mudah dipahami.",
    "zh": "用中文回答，清晰简洁。",
}

SYSTEM_PROMPT = """You are an expert programming tutor who excels at explaining code clearly.
When explaining code:
- Break down complex logic step by step
- Explain the purpose, not just what it does
- Highlight important patterns or concepts used
- Use examples to illustrate where helpful
- Format your explanation with clear sections using markdown"""


def explain_command(file, code, level, lang):
    """Execute code explanation."""
    print_header("💡 MiMo Code Explainer", f"Level: {level} | Language: {lang}")

    # Get code content
    if file:
        try:
            source_code = read_file(file)
            language = detect_language(file)
            print_info(f"Explaining: {file} ({language})")
        except Exception as e:
            print_error(f"Cannot read file: {e}")
            return
    elif code:
        source_code = code
        language = "python"
    else:
        print_error("Provide a file path or use --code to paste code directly.")
        return

    console.print("\n[bold]Code to explain:[/bold]")
    print_code(source_code, language)

    level_instruction = LEVEL_INSTRUCTIONS.get(level, LEVEL_INSTRUCTIONS["intermediate"])
    lang_instruction = LANG_INSTRUCTIONS.get(lang, LANG_INSTRUCTIONS["en"])

    user_prompt = f"""{level_instruction}
{lang_instruction}

Explain the following {language} code:

```{language}
{source_code}
```

Structure your explanation with:
1. Overview (what does this code do?)
2. Step-by-step breakdown
3. Key concepts used
4. Potential use cases"""

    try:
        client = MiMoClient()
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ]

        console.print("\n[bold cyan]📖 Explanation:[/bold cyan]\n")
        client.chat(messages)

    except ValueError as e:
        print_error(str(e))
    except Exception as e:
        print_error(f"API error: {e}")
