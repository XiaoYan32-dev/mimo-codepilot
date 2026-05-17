"""
MiMo CodePilot - AI-powered code helper CLI
"""

import click
from rich.console import Console
from rich.panel import Panel
from rich import print as rprint

from mimo_codepilot.commands.review import review_command
from mimo_codepilot.commands.explain import explain_command
from mimo_codepilot.commands.generate import generate_command
from mimo_codepilot.commands.chat import chat_command

console = Console()

BANNER = """
[bold cyan]
  __  __ _ __  __        ____          _      ____  _ _       _   
 |  \/  (_)  \/  | ___  / ___|___   __| | ___|  _ \(_) | ___ | |_ 
 | |\/| | | |\/| |/ _ \| |   / _ \ / _` |/ _ \ |_) | | |/ _ \| __|
 | |  | | | |  | | (_) | |__| (_) | (_| |  __/  __/| | | (_) | |_ 
 |_|  |_|_|_|  |_|\___/ \____\___/ \__,_|\___|_|   |_|_|\___/ \__|
[/bold cyan]
[dim]AI-powered code helper using Xiaomi MiMo API[/dim]
"""

@click.group()
@click.version_option(version="1.0.0", prog_name="MiMo CodePilot")
def cli():
    """🤖 MiMo CodePilot — Your AI-powered coding assistant powered by Xiaomi MiMo API.
    
    \b
    Features:
      • review   — AI code review for bugs & improvements
      • explain  — Understand any code in plain language
      • generate — Generate code from natural language
      • chat     — Interactive coding assistant session
    """
    pass


@cli.command("review")
@click.argument("file", type=click.Path(exists=True), required=False)
@click.option("--code", "-c", help="Paste code directly as string")
@click.option("--lang", "-l", default="auto", help="Programming language (default: auto-detect)")
@click.option("--focus", "-f", 
              type=click.Choice(["bugs", "security", "performance", "style", "all"]),
              default="all", help="Review focus area")
@click.option("--output", "-o", type=click.Path(), help="Save output to file")
def review(file, code, lang, focus, output):
    """🔍 Review code for bugs, security issues, and improvements.
    
    \b
    Examples:
      mimo review app.py
      mimo review app.py --focus security
      mimo review --code "def foo(): pass" --lang python
    """
    review_command(file=file, code=code, lang=lang, focus=focus, output=output)


@cli.command("explain")
@click.argument("file", type=click.Path(exists=True), required=False)
@click.option("--code", "-c", help="Paste code directly as string")
@click.option("--level", "-l",
              type=click.Choice(["beginner", "intermediate", "expert"]),
              default="intermediate", help="Explanation detail level")
@click.option("--lang", default="en", help="Output language (en/id/zh)")
def explain(file, code, level, lang):
    """💡 Explain what code does in plain language.
    
    \b
    Examples:
      mimo explain complex_algo.py
      mimo explain --code "lambda x: x*2" --level beginner
    """
    explain_command(file=file, code=code, level=level, lang=lang)


@cli.command("generate")
@click.argument("description", nargs=-1, required=True)
@click.option("--lang", "-l", default="python", help="Target programming language")
@click.option("--style", "-s",
              type=click.Choice(["minimal", "documented", "production"]),
              default="documented", help="Code style/verbosity")
@click.option("--output", "-o", type=click.Path(), help="Save generated code to file")
def generate(description, lang, style, output):
    """✨ Generate code from a natural language description.
    
    \b
    Examples:
      mimo generate "REST API endpoint for user login" --lang python
      mimo generate "binary search function" --lang typescript --style production
    """
    prompt = " ".join(description)
    generate_command(description=prompt, lang=lang, style=style, output=output)


@cli.command("chat")
@click.option("--context", type=click.Path(exists=True), help="Load a file as context")
@click.option("--model", default="MiMo-7B-RL", help="MiMo model to use")
def chat(context, model):
    """💬 Start an interactive AI coding chat session.
    
    \b
    Examples:
      mimo chat
      mimo chat --context myproject.py
    """
    chat_command(context_file=context, model=model)


@cli.command("models")
def models():
    """📋 List available MiMo models."""
    from mimo_codepilot.client import MiMoClient
    client = MiMoClient()
    client.list_models()


def main():
    console.print(BANNER)
    cli()


if __name__ == "__main__":
    main()
