from typer.testing import CliRunner

from prabitor import __version__
from prabitor.cli import app

runner = CliRunner()


def test_version_command_prints_package_version() -> None:
    result = runner.invoke(app, ["version"])

    assert result.exit_code == 0
    assert result.stdout.strip() == __version__


def test_bare_invocation_shows_help_without_error() -> None:
    result = runner.invoke(app, [])

    assert "Describe an item" in result.stdout
