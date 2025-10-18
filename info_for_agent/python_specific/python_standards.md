# Python Coding Standards and Best Practices

## Code Quality Standards
- Use black for code formatting
- Use isort for import organization
- Use ruff for linting
- Use mypy for type checking
- Maintain consistent code style throughout
- **Keep prompts outside of code**: Store AI prompts in separate template files or configuration, not hardcoded in Python files
- **Method length limit**: Keep methods under 20 lines each for readability
- **File length limit**: If files exceed 300 lines, split into multiple files
- **Single Responsibility**: Each method should do one thing well

## Python Project Configuration
- Use pyproject.toml for modern Python project configuration
- Always include LICENSE file (required for build systems)
- Use type hints throughout the codebase
- Implement comprehensive testing with pytest
- Use Pydantic for data validation and settings management
- Follow SOLID principles for maintainable code
- Create environment templates (env.template) for easy setup
- Separate unit tests from integration tests
- Use mock objects for external dependencies in tests

## Build System Requirements
- Always create LICENSE file when setting up new projects
- Use hatchling as build backend for Python projects
- Ensure all referenced files exist in pyproject.toml
- Validate package structure before building
- Use uv sync --dev for better error messages

## Testing Strategy
- Write unit tests for all core functionality
- Use integration tests for complete workflows
- Mock external API calls in unit tests
- Aim for >90% test coverage on core functionality
- Use pytest fixtures for consistent test data
- Test both success and failure scenarios
- Don't mix tests with source code
- Avoid slow external calls in unit tests
- Use proper test organization from project start
- Implement proper mocking strategies

## Configuration Management
- Use environment variables for sensitive configuration
- Provide .env.template files for easy setup
- Use Pydantic BaseSettings for configuration validation
- Validate configuration on startup with clear error messages
- Avoid hardcoded configuration values
- Always provide environment templates
- Validate configuration on startup
- Use proper configuration management patterns

## Error Handling
- Implement graceful degradation for external service failures
- Use structured logging with appropriate log levels
- Provide fallback mechanisms for critical operations
- Include context information in error messages

## Documentation Requirements
- Create comprehensive README.md with:
  - Project description
  - Installation instructions
  - Quick start guide
  - Configuration options
  - Usage examples
  - Development setup
- Maintain CHANGELOG.md following Keep a Changelog format
- Use docstrings for all functions and classes
- Provide type hints for all function signatures

## Dependency Management
- Use uv for significantly faster dependency resolution
- Use lock files for reproducible builds
- Include only necessary packages
- Avoid hardcoding API keys or sensitive data
- Use virtual environments for all Python projects
- Pin dependency versions for reproducible builds
- Separate production and development dependencies
- Keep dependencies updated regularly
- Use security scanning tools
- Minimize attack surface by including only necessary dependencies
