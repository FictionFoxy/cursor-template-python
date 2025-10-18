#!/usr/bin/env python3
"""
Automated setup script for Python Template Project.
This script sets up the development environment and initializes the project.
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path
from typing import Optional


def run_command(command: str, cwd: Optional[Path] = None) -> bool:
    """Run a command and return True if successful."""
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True,
        )
        print(f"✅ {command}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {command}")
        print(f"Error: {e.stderr}")
        return False


def check_requirements() -> bool:
    """Check if required tools are installed."""
    print("🔍 Checking requirements...")
    
    # Check Python version
    if sys.version_info < (3, 12):
        print("❌ Python 3.12+ is required")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}")
    
    # Check if uv is installed
    if not shutil.which("uv"):
        print("❌ UV package manager is not installed")
        print("Install it from: https://docs.astral.sh/uv/")
        return False
    print("✅ UV package manager")
    
    return True


def setup_environment() -> bool:
    """Set up the environment file."""
    print("🔧 Setting up environment...")
    
    env_file = Path(".env")
    env_template = Path("env.template")
    
    if not env_template.exists():
        print("❌ env.template not found")
        return False
    
    if not env_file.exists():
        shutil.copy(env_template, env_file)
        print("✅ Created .env from template")
    else:
        print("ℹ️  .env already exists, skipping")
    
    return True


def install_dependencies() -> bool:
    """Install project dependencies."""
    print("📦 Installing dependencies...")
    
    if not run_command("uv sync --dev"):
        print("❌ Failed to install dependencies")
        return False
    
    return True


def setup_pre_commit() -> bool:
    """Set up pre-commit hooks."""
    print("🔒 Setting up pre-commit hooks...")
    
    if not run_command("uv run pre-commit install"):
        print("❌ Failed to install pre-commit hooks")
        return False
    
    return True


def run_initial_tests() -> bool:
    """Run initial tests to verify setup."""
    print("🧪 Running initial tests...")
    
    if not run_command("uv run pytest --version"):
        print("❌ pytest not working")
        return False
    
    print("✅ Test environment ready")
    return True


def create_directories() -> bool:
    """Create necessary directories."""
    print("📁 Creating project directories...")
    
    directories = [
        "src/python_template",
        "tests/unit",
        "tests/integration",
        "data",
        "scripts",
        "logs",
        "debug",
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✅ Created {directory}/")
    
    return True


def create_initial_files() -> bool:
    """Create initial Python files."""
    print("📝 Creating initial files...")
    
    # Create main package __init__.py
    init_file = Path("src/python_template/__init__.py")
    if not init_file.exists():
        init_file.write_text('"""Python Template Package."""\n\n__version__ = "0.1.0"\n')
        print("✅ Created src/python_template/__init__.py")
    
    # Create main.py
    main_file = Path("src/python_template/main.py")
    if not main_file.exists():
        main_content = '''"""Main entry point for the application."""

import sys
from pathlib import Path

from python_template.config import Settings


def main() -> int:
    """Main entry point."""
    settings = Settings()
    print(f"Hello from {settings.app_name}!")
    print(f"Debug mode: {settings.debug}")
    print(f"Log level: {settings.log_level}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''
        main_file.write_text(main_content)
        print("✅ Created src/python_template/main.py")
    
    # Create config.py
    config_file = Path("src/python_template/config.py")
    if not config_file.exists():
        config_content = '''"""Configuration management using Pydantic."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""
    
    app_name: str = "Python Template"
    debug: bool = False
    log_level: str = "INFO"
    
    class Config:
        """Pydantic configuration."""
        env_file = ".env"
        case_sensitive = False
'''
        config_file.write_text(config_content)
        print("✅ Created src/python_template/config.py")
    
    # Create conftest.py
    conftest_file = Path("tests/conftest.py")
    if not conftest_file.exists():
        conftest_content = '''"""Shared pytest fixtures."""

import pytest
from python_template.config import Settings


@pytest.fixture
def settings() -> Settings:
    """Provide test settings."""
    return Settings(
        app_name="Test App",
        debug=True,
        log_level="DEBUG",
    )
'''
        conftest_file.write_text(conftest_content)
        print("✅ Created tests/conftest.py")
    
    return True


def main() -> int:
    """Main setup function."""
    print("🚀 Setting up Python Template Project...")
    print("=" * 50)
    
    steps = [
        ("Check requirements", check_requirements),
        ("Create directories", create_directories),
        ("Create initial files", create_initial_files),
        ("Setup environment", setup_environment),
        ("Install dependencies", install_dependencies),
        ("Setup pre-commit", setup_pre_commit),
        ("Run initial tests", run_initial_tests),
    ]
    
    for step_name, step_func in steps:
        print(f"\n📋 {step_name}...")
        if not step_func():
            print(f"\n❌ Setup failed at: {step_name}")
            return 1
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Edit .env file with your configuration")
    print("2. Run tests: uv run pytest")
    print("3. Start coding!")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
