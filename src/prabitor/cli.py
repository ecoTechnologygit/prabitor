"""Command-line entry point for prabitor."""

import typer

from prabitor import __version__

app = typer.Typer(no_args_is_help=True)


@app.callback()
def main() -> None:
    """Describe an item; prabitor sources the materials to build it."""


@app.command()
def version() -> None:
    """Print the installed prabitor version."""
    typer.echo(__version__)


if __name__ == "__main__":
    app()
