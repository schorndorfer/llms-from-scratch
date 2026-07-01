"""Click-based CLI entry point for llms-from-scratch."""

from __future__ import annotations

import click

from scratch import __version__


@click.group()
@click.version_option(version=__version__, prog_name="scratch")
def main() -> None:
    """scratch command line interface."""


@main.command()
def hello() -> None:
    """Print a friendly greeting."""
    click.echo("Hello from scratch!")


@main.command()
def tui() -> None:
    """Launch the interactive Textual UI."""
    from scratch.tui import run

    run()


if __name__ == "__main__":
    main()
