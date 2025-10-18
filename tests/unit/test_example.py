"""Example unit tests for the Python Template Project."""

import pytest
from python_template.config import Settings


class TestSettings:
    """Test the Settings configuration class."""

    def test_default_settings(self) -> None:
        """Test that default settings are correct."""
        settings = Settings()
        assert settings.app_name == "Python Template"
        assert settings.debug is False
        assert settings.log_level == "INFO"

    def test_custom_settings(self) -> None:
        """Test that custom settings work."""
        settings = Settings(
            app_name="Test App",
            debug=True,
            log_level="DEBUG",
        )
        assert settings.app_name == "Test App"
        assert settings.debug is True
        assert settings.log_level == "DEBUG"

    def test_settings_from_env(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Test that settings can be loaded from environment variables."""
        monkeypatch.setenv("APP_NAME", "Env Test App")
        monkeypatch.setenv("DEBUG", "true")
        monkeypatch.setenv("LOG_LEVEL", "WARNING")
        
        settings = Settings()
        assert settings.app_name == "Env Test App"
        assert settings.debug is True
        assert settings.log_level == "WARNING"


class TestMain:
    """Test the main application entry point."""

    def test_main_function_exists(self) -> None:
        """Test that the main function can be imported."""
        from python_template.main import main
        assert callable(main)

    def test_main_returns_zero(self) -> None:
        """Test that main function returns 0 on success."""
        from python_template.main import main
        result = main()
        assert result == 0
