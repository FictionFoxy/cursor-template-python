# Project Development Lessons Learned

This document captures key insights, errors encountered, and solutions that can be applied to other Python projects.

**Last Updated**: 2025-10-18 01:33:31

## Recent Updates
- **2025-01-18 20:35**: Added code organization rules - methods max 20 lines, files max 300 lines, split large files
- **2025-01-18 20:30**: Fixed ImageUpscaler method names - use `upscale_image()` and `download_upscaled_image()`, not `upscale_image_api_call()` and `_download_upscaled_image()`
- **2025-01-18 20:25**: Fixed upscaling method name issue in generate_small_batch_images.py
- **2025-01-18 20:20**: Successfully generated 3 images for each fruit/vegetable in small batch
- **2025-01-18 20:15**: Fixed CSV parsing issue and Groq prompt generation error
- **2025-10-18**: Reorganized .cursorrules file to use configuration variables at the beginning instead of hardcoded numbers throughout
- **2025-10-18**: Added Runware API integration for image generation with models under $0.01
- **2025-10-18**: Implemented external prompt templates to keep AI prompts outside of code
- **2025-10-18**: Added Adobe Stock categories integration for intelligent category selection
- **2025-10-18**: Created comprehensive Runware API clients for image upscaling and model search
- **2025-10-18**: Developed pomegranate pricing analysis using Groq-generated prompts

## Table of Contents
1. [Project Structure & Organization](#project-structure--organization)
2. [Dependency Management](#dependency-management)
3. [Build System Issues](#build-system-issues)
4. [Testing Strategies](#testing-strategies)
5. [Configuration Management](#configuration-management)
6. [Code Organization Patterns](#code-organization-patterns)
7. [Error Handling Patterns](#error-handling-patterns)
8. [Development Workflow](#development-workflow)

## Project Structure & Organization

### Key Insights
- **Self-contained projects**: Always organize projects in their own dedicated folders
- **Clear separation**: Keep source code, tests, data, and scripts in separate directories
- **Avoid duplication**: Watch for duplicate directories/files during project setup

### Recommended Structure
```
project-name/
├── pyproject.toml          # Modern Python configuration
├── README.md              # Documentation
├── CHANGELOG.md           # Version tracking
├── LICENSE                # License file (required for build)
├── .gitignore             # Git ignore rules
├── env.template           # Environment variables template
├── setup.py               # Quick setup script
├── src/                   # Source code
│   └── package_name/
├── tests/                 # Test suite
│   ├── unit/
│   └── integration/
├── data/                  # Data files
└── scripts/               # Executable scripts
```

### Common Mistakes
- **Nested project directories**: Avoid creating `project/project/src/` structures
- **Missing LICENSE**: Always include LICENSE file when using build systems
- **Inconsistent naming**: Use consistent naming conventions throughout

## Dependency Management

### Modern Python Package Management
- **Use `uv` instead of `pip`**: Faster, more reliable dependency resolution
- **Use `pyproject.toml`**: Modern standard for Python project configuration
- **Separate dev dependencies**: Use `[project.optional-dependencies]` for dev tools

### Installation Commands
```bash
# Install all dependencies including dev
uv sync --dev

# Install only production dependencies
uv sync

# Run commands in virtual environment
uv run pytest
uv run python scripts/main.py
```

### Common Issues
- **Missing LICENSE file**: Causes build failures with hatchling
- **Incorrect package structure**: Ensure `src/` layout is properly configured
- **Version conflicts**: Use `uv` for better dependency resolution

## Build System Issues

### Error: License file does not exist
**Error Message:**
```
OSError: License file does not exist: LICENSE
```

**Root Cause:** The `pyproject.toml` references a LICENSE file that doesn't exist.

**Solution:**
1. Create a LICENSE file (MIT, Apache, etc.)
2. Ensure the filename matches exactly what's referenced in `pyproject.toml`

**Prevention:**
- Always create LICENSE file when setting up new projects
- Use templates for common licenses
- Include LICENSE in project templates

### Error: Build backend failures
**Common Causes:**
- Missing required files (LICENSE, README)
- Incorrect package structure
- Invalid metadata in pyproject.toml

**Debugging Steps:**
1. Check if all referenced files exist
2. Validate pyproject.toml syntax
3. Ensure proper package structure
4. Use `uv sync --dev` for better error messages

## Testing Strategies

### Test Organization
- **Unit tests**: Fast, isolated, no external dependencies
- **Integration tests**: Test complete workflows with real dependencies
- **Mock external services**: Use mocks for API calls in unit tests

### Test Commands
```bash
# Run all tests
uv run pytest

# Run only unit tests (fast)
uv run pytest tests/unit/

# Run with coverage
uv run pytest --cov=src/package_name

# Run specific test file
uv run pytest tests/unit/test_models.py -v
```

### Testing Best Practices
- **Mock external dependencies**: Use `unittest.mock` for API calls
- **Test data management**: Use fixtures for consistent test data
- **Error scenarios**: Test both success and failure cases
- **Coverage targets**: Aim for >90% coverage on core functionality

## Configuration Management

### Environment Variables
- **Use `.env` files**: Store sensitive configuration
- **Provide templates**: Create `env.template` for easy setup
- **Validate configuration**: Use Pydantic for settings validation

### Configuration Pattern
```python
from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    api_key: str = Field(..., env="API_KEY")
    model: str = Field(default="default-model", env="MODEL")
    
    class Config:
        env_file = ".env"
        case_sensitive = False
```

### Setup Automation
- **Create setup scripts**: Automate environment setup
- **Validate configuration**: Check required settings on startup
- **Provide clear error messages**: Help users fix configuration issues

## Code Organization Patterns

### SOLID Principles Implementation
- **Single Responsibility**: Each class has one clear purpose
- **Open/Closed**: Use abstract base classes for extensibility
- **Liskov Substitution**: Proper inheritance hierarchies
- **Interface Segregation**: Focused, minimal interfaces
- **Dependency Inversion**: Depend on abstractions, not concretions

### Service Layer Pattern
```python
# Abstract base class
class ServiceInterface(ABC):
    @abstractmethod
    def process(self, data: Any) -> Any:
        pass

# Concrete implementation
class ConcreteService(ServiceInterface):
    def __init__(self, dependency: DependencyInterface):
        self.dependency = dependency
    
    def process(self, data: Any) -> Any:
        return self.dependency.process(data)
```

### Model Organization
- **Separate concerns**: Models, services, utilities in different modules
- **Use Pydantic**: For data validation and serialization
- **Type hints**: Always use type hints for better code quality

## Error Handling Patterns

### Graceful Degradation
```python
try:
    result = external_service.process(data)
except Exception as e:
    logger.error(f"External service failed: {e}")
    result = fallback_process(data)
```

### Logging Strategy
- **Structured logging**: Use consistent log formats
- **Different levels**: INFO for normal flow, ERROR for failures
- **Context information**: Include relevant data in log messages

### Fallback Mechanisms
- **Default values**: Provide sensible defaults
- **Retry logic**: Implement retry for transient failures
- **Circuit breakers**: Prevent cascading failures

## Development Workflow

### Project Setup Checklist
1. ✅ Create project directory structure
2. ✅ Initialize `pyproject.toml` with proper metadata
3. ✅ Create LICENSE file
4. ✅ Set up `.gitignore`
5. ✅ Create environment template
6. ✅ Implement core functionality
7. ✅ Write comprehensive tests
8. ✅ Create documentation
9. ✅ Set up CI/CD (if applicable)

### Development Commands
```bash
# Setup new project
python setup.py

# Install dependencies
uv sync --dev

# Run tests
uv run pytest

# Format code
uv run black src/ tests/
uv run isort src/ tests/

# Lint code
uv run ruff check src/ tests/

# Type checking
uv run mypy src/
```

### Debugging Strategies
- **Verbose test output**: Use `-v` flag for detailed test results
- **Logging levels**: Adjust logging levels for debugging
- **Isolated testing**: Test individual components separately
- **Mock external services**: Use mocks to isolate issues

## Common Pitfalls & Solutions

### 1. Missing LICENSE File
**Problem:** Build system fails with "License file does not exist"
**Solution:** Create LICENSE file with appropriate license text
**Prevention:** Include LICENSE in project templates

### 2. Duplicate Directory Structures
**Problem:** Confusion with nested project directories
**Solution:** Clean up duplicate directories, maintain single source of truth
**Prevention:** Use clear project organization from start

### 3. Dependency Resolution Issues
**Problem:** Package conflicts and installation failures
**Solution:** Use `uv` for better dependency management
**Prevention:** Pin dependency versions, use virtual environments

### 4. Configuration Management
**Problem:** Hardcoded values, missing environment setup
**Solution:** Use environment variables and configuration classes
**Prevention:** Always use configuration management from start

### 5. Test Organization
**Problem:** Tests mixed with source code, no clear separation
**Solution:** Separate test directories, use proper test structure
**Prevention:** Set up test structure early in project lifecycle

### 6. Method Name Verification
**Problem:** Using incorrect method names when calling service methods
**Solution:** Always check actual method names in source code before using
**Prevention:** Use IDE autocomplete, read documentation, or use `dir()` to inspect objects
**Example:** Using `upscale_image_api_call()` instead of `upscale_image()` in ImageUpscaler service

### 7. Code Organization and Length Limits
**Problem:** Methods and files becoming too long, reducing readability and maintainability
**Solution:** Enforce strict length limits - methods max 20 lines, files max 300 lines
**Prevention:** Split large methods into smaller, focused functions; split large files into multiple modules
**Benefits:** Better readability, easier testing, improved maintainability, clearer single responsibility

## Reusable Templates

### Project Template Structure
```
template-project/
├── pyproject.toml
├── README.md
├── CHANGELOG.md
├── LICENSE
├── .gitignore
├── env.template
├── setup.py
├── src/
│   └── package_name/
├── tests/
│   ├── unit/
│   └── integration/
├── data/
└── scripts/
```

### Essential Files to Include
- **LICENSE**: Required for build systems
- **env.template**: For easy environment setup
- **setup.py**: For automated project setup
- **conftest.py**: For shared test fixtures
- **.gitignore**: For proper version control

## Performance Considerations

### Dependency Management
- **Use `uv`**: Significantly faster than pip
- **Lock files**: Use lock files for reproducible builds
- **Minimal dependencies**: Only include necessary packages

### Testing Performance
- **Parallel execution**: Use `pytest-xdist` for parallel test execution
- **Mock external services**: Avoid slow external calls in tests
- **Test data management**: Use efficient test data generation

### Build Performance
- **Incremental builds**: Use build systems that support incremental builds
- **Caching**: Leverage build caches for faster rebuilds
- **Minimal rebuilds**: Structure code to minimize rebuild scope

## Security Considerations

### API Key Management
- **Environment variables**: Never hardcode API keys
- **Template files**: Provide templates without real keys
- **Validation**: Validate API keys on startup

### Dependency Security
- **Regular updates**: Keep dependencies updated
- **Security scanning**: Use tools to scan for vulnerabilities
- **Minimal attack surface**: Only include necessary dependencies

## Documentation Best Practices

### README Structure
1. Project description
2. Installation instructions
3. Quick start guide
4. Configuration options
5. Usage examples
6. Development setup
7. Contributing guidelines

### Code Documentation
- **Docstrings**: Use consistent docstring format
- **Type hints**: Always include type hints
- **Comments**: Explain complex logic
- **Examples**: Provide usage examples

## Conclusion

This document captures the key lessons learned from building a Python project with modern tooling. The patterns and solutions described here can be applied to other projects to avoid common pitfalls and establish good practices from the start.

Key takeaways:
1. Always use modern Python tooling (`uv`, `pyproject.toml`)
2. Include all required files (LICENSE, proper structure)
3. Implement comprehensive testing strategies
4. Use proper configuration management
5. Follow SOLID principles for maintainable code
6. Document everything for future maintainers

Remember: Good project structure and practices established early save significant time and effort later in the project lifecycle.
