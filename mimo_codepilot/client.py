"""
MiMo API Client — wraps OpenAI-compatible MiMo API
"""

import os
from typing import Optional, Generator
from openai import OpenAI
from rich.console import Console
from rich.table import Table

console = Console()

MIMO_BASE_URL = "https://api.xiaomimimo.com/v1"

AVAILABLE_MODELS = [
    {"id": "MiMo-7B-RL",        "type": "Reasoning",   "description": "Flagship reasoning model — best for code review & logic"},
    {"id": "MiMo-VL-7B-RL",     "type": "Multimodal",  "description": "Vision-language model — understands images + code"},
    {"id": "MiMo-7B-SFT",       "type": "Instruction", "description": "Fast instruction-following — great for code generation"},
]

DEFAULT_MODEL = "MiMo-7B-RL"


class MiMoClient:
    def __init__(self, api_key: Optional[str] = None, model: Optional[str] = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY")
        if not self.api_key:
            raise ValueError(
                "[red]❌ MIMO_API_KEY not found.[/red]\n"
                "Set it via: export MIMO_API_KEY=your_key_here\n"
                "Or create a .env file — see .env.example"
            )
        self.model = model or os.getenv("MIMO_MODEL", DEFAULT_MODEL)
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=MIMO_BASE_URL,
        )

    def chat(
        self,
        messages: list[dict],
        model: Optional[str] = None,
        temperature: float = 0.2,
        max_tokens: int = 4096,
        stream: bool = True,
    ) -> str:
        """Send messages to MiMo and return the response."""
        target_model = model or self.model
        
        if stream:
            return self._stream_response(messages, target_model, temperature, max_tokens)
        else:
            response = self.client.chat.completions.create(
                model=target_model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content

    def _stream_response(
        self, messages: list[dict], model: str, temperature: float, max_tokens: int
    ) -> str:
        """Stream response tokens to terminal."""
        full_response = ""
        with self.client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=True,
        ) as stream:
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                print(delta, end="", flush=True)
                full_response += delta
        print()  # newline after stream
        return full_response

    def list_models(self):
        """Display available MiMo models in a rich table."""
        table = Table(title="🤖 Available MiMo Models", show_header=True, header_style="bold cyan")
        table.add_column("Model ID", style="green", no_wrap=True)
        table.add_column("Type", style="yellow")
        table.add_column("Best For", style="dim")

        for m in AVAILABLE_MODELS:
            table.add_row(m["id"], m["type"], m["description"])

        console.print(table)
        console.print(f"\n[dim]Current default: [bold]{self.model}[/bold][/dim]")
        console.print("[dim]Change via: export MIMO_MODEL=model_id[/dim]")
