import pytest
from unittest.mock import MagicMock, patch

from CodeInspector.cli import CodeInspectorCLI, main


class TestCodeInspectorCLI:
    def test_lint_returns_zero(self):
        """Test that lint returns 0 (success) for any input."""
        cli = CodeInspectorCLI()
        result = cli.lint(["test_file.py"])
        assert result == 0

    def test_lint_with_config(self):
        """Test that lint accepts a config_file parameter."""
        cli = CodeInspectorCLI()
        result = cli.lint(["test_file.py"], config_file="config.ini")
        assert result == 0

    def test_format_returns_zero(self):
        """Test that format returns 0 (success) for any input."""
        cli = CodeInspectorCLI()
        result = cli.format(["test_file.py"])
        assert result == 0

    def test_format_with_style_guide(self):
        """Test that format accepts a style_guide parameter."""
        cli = CodeInspectorCLI()
        result = cli.format(["test_file.py"], style_guide="pep8")
        assert result == 0

    def test_lint_empty_files(self):
        """Test lint with empty file list."""
        cli = CodeInspectorCLI()
        result = cli.lint([])
        assert result == 0

    def test_format_empty_files(self):
        """Test format with empty file list."""
        cli = CodeInspectorCLI()
        result = cli.format([])
        assert result == 0

    def test_main_with_help(self):
        """Test that main raises SystemExit when --help is passed."""
        with pytest.raises(SystemExit) as exc_info:
            with patch("sys.argv", ["CodeInspector", "--help"]):
                main()
        assert exc_info.value.code == 0
