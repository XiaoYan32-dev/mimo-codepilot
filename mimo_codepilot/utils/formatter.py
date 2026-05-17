"""
Output formatting utilities using Rich
"""

from rich.console import Console
from rich.syntax import Syntax
from rich.panel import Panel
from rich.markdown import Markdown
from rich.rule import Rule
import re

console = Console()


def print_header(title: str, subtitle: str = ""):
    console.print(Rule(f"[bold cyan]{title}[/bold cyan]"))
    if subtitle:
        console.print(f"[dim]{subtitle}[/dim]\n")


def print_code(code: str, language: str = "python"):
    syntax = Syntax(code, language, theme="monokai", line_numbers=True, word_wrap=True)
    console.print(Panel(syntax, border_style="cyan"))


def print_result(content: str, title: str = "Result"):
    console.print(Panel(Markdown(content), title=f"[bold green]{title}[/bold green]", border_style="green"))


def print_error(message: str):
    console.print(Panel(f"[red]{message}[/red]", title="[bold red]Error[/bold red]", border_style="red"))


def print_success(message: str):
    console.print(f"[bold green]✅ {message}[/bold green]")


def print_warning(message: str):
    console.print(f"[bold yellow]⚠️  {message}[/bold yellow]")


def print_info(message: str):
    console.print(f"[cyan]ℹ️  {message}[/cyan]")


def read_file(path: str) -> str:
    """Read file content and return as string."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def detect_language(file_path: str) -> str:
    """Detect language from file extension."""
    ext_map = {
        ".py": "python", ".js": "javascript", ".ts": "typescript",
        ".jsx": "jsx", ".tsx": "tsx", ".go": "go", ".rs": "rust",
        ".java": "java", ".cpp": "cpp", ".c": "c", ".cs": "csharp",
        ".rb": "ruby", ".php": "php", ".swift": "swift", ".kt": "kotlin",
        ".sh": "bash", ".sql": "sql", ".html": "html", ".css": "css",
        ".json": "json", ".yaml": "yaml", ".yml": "yaml", ".md": "markdown",
    }
    import os
    _, ext = os.path.splitext(file_path)
    return ext_map.get(ext.lower(), "text")


def save_output(content: str, output_path: str):
    """Save output to file."""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    print_success(f"Output saved to: {output_path}")
