"""Textual-based TUI for llms-from-scratch."""

from __future__ import annotations

from textual.app import App, ComposeResult
from textual.containers import Vertical
from textual.widgets import Footer, Header, Static


class LLMsFromScratchApp(App):
    """A simple Textual application for llms-from-scratch."""

    CSS = """
    Screen {
        align: center middle;
    }

    #welcome {
        border: heavy $accent;
        padding: 2 4;
        width: auto;
        height: auto;
    }
    """

    BINDINGS = [("q", "quit", "Quit")]

    def compose(self) -> ComposeResult:
        yield Header()
        with Vertical(id="welcome"):
            yield Static("Welcome to llms-from-scratch!")
            yield Static("Press [b]q[/b] to quit.")
        yield Footer()


def run() -> None:
    """Run the Textual application."""
    LLMsFromScratchApp().run()


if __name__ == "__main__":
    run()
