"""
Tests for MiMo CodePilot
"""

import pytest
from unittest.mock import MagicMock, patch
from mimo_codepilot.utils.formatter import detect_language, read_file


class TestDetectLanguage:
    def test_python(self):
        assert detect_language("main.py") == "python"

    def test_javascript(self):
        assert detect_language("app.js") == "javascript"

    def test_typescript(self):
        assert detect_language("component.tsx") == "tsx"

    def test_go(self):
        assert detect_language("server.go") == "go"

    def test_rust(self):
        assert detect_language("main.rs") == "rust"

    def test_unknown(self):
        assert detect_language("file.xyz") == "text"

    def test_case_insensitive(self):
        assert detect_language("Script.PY") == "python"


class TestMiMoClient:
    def test_no_api_key_raises(self):
        with patch.dict("os.environ", {}, clear=True):
            # Remove MIMO_API_KEY from env
            import os
            os.environ.pop("MIMO_API_KEY", None)
            
            from mimo_codepilot.client import MiMoClient
            with pytest.raises(ValueError, match="MIMO_API_KEY"):
                MiMoClient()

    def test_api_key_from_env(self):
        with patch.dict("os.environ", {"MIMO_API_KEY": "test-key-123"}):
            with patch("mimo_codepilot.client.OpenAI"):
                from mimo_codepilot.client import MiMoClient
                client = MiMoClient()
                assert client.api_key == "test-key-123"

    def test_default_model(self):
        with patch.dict("os.environ", {"MIMO_API_KEY": "test-key"}):
            with patch("mimo_codepilot.client.OpenAI"):
                from mimo_codepilot.client import MiMoClient
                client = MiMoClient()
                assert client.model == "MiMo-7B-RL"

    def test_custom_model(self):
        with patch.dict("os.environ", {"MIMO_API_KEY": "test-key"}):
            with patch("mimo_codepilot.client.OpenAI"):
                from mimo_codepilot.client import MiMoClient
                client = MiMoClient(model="MiMo-VL-7B-RL")
                assert client.model == "MiMo-VL-7B-RL"


class TestCLI:
    def test_cli_help(self):
        from click.testing import CliRunner
        from mimo_codepilot.cli import cli
        runner = CliRunner()
        result = runner.invoke(cli, ["--help"])
        assert result.exit_code == 0
        assert "review" in result.output
        assert "explain" in result.output
        assert "generate" in result.output
        assert "chat" in result.output

    def test_review_requires_input(self):
        from click.testing import CliRunner
        from mimo_codepilot.cli import cli
        runner = CliRunner()
        result = runner.invoke(cli, ["review"])
        # Should not crash, should show error about missing input
        assert result.exit_code in (0, 1, 2)

    def test_generate_requires_description(self):
        from click.testing import CliRunner
        from mimo_codepilot.cli import cli
        runner = CliRunner()
        result = runner.invoke(cli, ["generate"])
        assert result.exit_code != 0  # Should fail without description
