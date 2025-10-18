# Reusable Patterns and Best Practices

## Service Layer Pattern
- Use abstract base classes for interfaces
- Implement dependency injection
- Separate business logic from data access
- Use proper error handling and logging

## Configuration Pattern
- Use Pydantic BaseSettings for configuration
- Validate configuration on startup
- Provide clear error messages for missing configuration
- Use environment variable templates

## Testing Pattern
- Separate unit and integration tests
- Use fixtures for consistent test data
- Mock external dependencies
- Test both success and failure scenarios

## Key Principles to Always Remember
- User preferences override standard practices
- Ask for confirmation before making changes to user's code
- Use modern tooling (uv, pyproject.toml, etc.)
- Include all required files (LICENSE, proper structure)
- Implement comprehensive testing strategies
- Use proper configuration management
- Follow SOLID principles for maintainable code
- Document everything for future maintainers
- Create self-contained, well-organized projects
- Provide clear error messages and debugging information

## Configuration Variables
- MAX_TITLE_LENGTH = 100
- MAX_KEYWORDS = 20
- TEST_COVERAGE_TARGET = 90
- DOCUMENTATION_UPDATE_INTERVAL_MINUTES = 1
- PYTHON_VERSION_MIN = "3.8"
- UV_VERSION_MIN = "0.1.0"
- PYTEST_VERSION_MIN = "7.0.0"
- MAX_METHOD_LINES = 20
- MAX_FILE_LINES = 300
