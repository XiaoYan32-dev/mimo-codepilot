"""
Generate Command — AI code generation using MiMo
"""

from rich.console import Console
from mimo_codepilot.client import MiMoClient
from mimo_codepilot.utils.formatter import (
    print_header, print_error, save_output, print_info
)

console = Console()

STYLE_INSTRUCTIONS = {
    "minimal": "Write minimal, clean code without extra comments. Focus on brevity.",
    "documented": "Write well-documented code with docstrings, type hints, and inline comments explaining key logic.",
    "production": """Write production-ready code with:
- Full docstrings and type hints
- Input validation and error handling
- Edge case handling  
- Unit test examples in comments
- Logging where appropriate""",
}

SYSTEM_PROMPT = """You are a senior software engineer who writes clean, efficient, production-quality code.
When generating code:
- Follow the language's best practices and idioms
- Use meaningful variable and function names
- Structure code logically
- Return ONLY the code (and minimal explanation if needed)
- Always include import statements
- Format output as a proper code block"""


def generate_command(description: str, lang: str, style: str, output):
    """Execute code generation."""
    print_header("✨ MiMo Code Generator", f"Language: {lang} | Style: {style}")
    print_info(f"Generating: {description}")

    style_instruction = STYLE_INSTRUCTIONS.get(style, STYLE_INSTRUCTIONS["documented"])

    user_prompt = f"""Generate {lang} code for the following:

"{description}"

Style requirements: {style_instruction}

Requirements:
- Language: {lang}
- Include all necessary imports
- Code should be complete and runnable
- Follow {lang} best practices"""

    try:
        client = MiMoClient()
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ]

        console.print(f"\n[bold cyan]🖊️  Generated {lang} Code:[/bold cyan]\n")
        result = client.chat(messages, temperature=0.3)

        if output:
            # Strip markdown code fences if present
            clean_code = result
            if "```" in result:
                lines = result.split("\n")
                clean_lines = [l for l in lines if not l.startswith("```")]
                clean_code = "\n".join(clean_lines)
            save_output(clean_code, output)
            print_info(f"Code saved to: {output}")

    except ValueError as e:
        print_error(str(e))
    except Exception as e:
        print_error(f"API error: {e}")
