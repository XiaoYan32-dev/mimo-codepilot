"""
Chat Command — Interactive AI coding assistant using MiMo
"""

from rich.console import Console
from rich.prompt import Prompt
from rich.rule import Rule
from mimo_codepilot.client import MiMoClient
from mimo_codepilot.utils.formatter import (
    print_header, print_error, read_file, print_info, print_warning
)

console = Console()

SYSTEM_PROMPT = """You are MiMo CodePilot, an expert AI coding assistant powered by Xiaomi MiMo.
You help developers with:
- Writing and debugging code
- Code reviews and refactoring suggestions  
- Explaining complex algorithms and patterns
- Architecture and design decisions
- Best practices across all major languages

Be conversational, helpful, and precise. Use code blocks for all code examples.
When you don't know something, say so clearly."""

HELP_TEXT = """
[bold cyan]Available commands:[/bold cyan]
  [green]/help[/green]     — Show this help message
  [green]/clear[/green]    — Clear conversation history
  [green]/context[/green]  — Show current context file
  [green]/model[/green]    — Show current model
  [green]/exit[/green]     — Exit chat

[dim]Press Ctrl+C or type /exit to quit[/dim]
"""


def chat_command(context_file, model):
    """Start interactive chat session."""
    print_header("💬 MiMo CodePilot Chat", "Interactive AI coding assistant")
    console.print(HELP_TEXT)

    # Initialize client
    try:
        client = MiMoClient(model=model)
    except ValueError as e:
        print_error(str(e))
        return

    # Build initial messages
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    # Load context file if provided
    context_content = None
    if context_file:
        try:
            context_content = read_file(context_file)
            context_msg = f"I'm loading this file as context for our conversation:\n\n```\n{context_content}\n```\n\nPlease acknowledge you've read it."
            messages.append({"role": "user", "content": context_msg})
            
            print_info(f"Context loaded: {context_file}")
            console.print("\n[bold cyan]MiMo:[/bold cyan] ", end="")
            response = client.chat(messages)
            messages.append({"role": "assistant", "content": response})
            console.print()
        except Exception as e:
            print_warning(f"Could not load context file: {e}")

    console.print(f"[dim]Using model: {client.model}[/dim]")
    console.print(Rule(style="dim"))

    # Main chat loop
    while True:
        try:
            user_input = Prompt.ask("\n[bold green]You[/bold green]").strip()

            if not user_input:
                continue

            # Handle commands
            if user_input.lower() in ("/exit", "/quit", "exit", "quit"):
                console.print("\n[cyan]👋 Goodbye! Happy coding![/cyan]")
                break

            if user_input.lower() == "/help":
                console.print(HELP_TEXT)
                continue

            if user_input.lower() == "/clear":
                messages = [{"role": "system", "content": SYSTEM_PROMPT}]
                if context_content:
                    messages.append({"role": "user", "content": f"Context file reloaded:\n\n```\n{context_content}\n```"})
                print_info("Conversation history cleared.")
                continue

            if user_input.lower() == "/context":
                if context_file:
                    print_info(f"Current context: {context_file}")
                else:
                    print_info("No context file loaded.")
                continue

            if user_input.lower() == "/model":
                print_info(f"Current model: {client.model}")
                continue

            # Add user message and get response
            messages.append({"role": "user", "content": user_input})
            console.print("\n[bold cyan]MiMo:[/bold cyan] ", end="")
            
            response = client.chat(messages)
            messages.append({"role": "assistant", "content": response})

        except KeyboardInterrupt:
            console.print("\n\n[cyan]👋 Chat ended. Happy coding![/cyan]")
            break
        except Exception as e:
            print_error(f"Error: {e}")
