# Development Workflow and Commands

## Development Commands
- Setup: python setup.py
- Install dependencies: uv sync --dev
- Run tests: uv run pytest
- Format code: uv run black src/ tests/
- Lint code: uv run ruff check src/ tests/
- Type check: uv run mypy src/

## Testing Commands
- Unit tests: uv run pytest tests/unit/ -v
- Integration tests: uv run pytest tests/integration/ -v
- Coverage: uv run pytest --cov=src/package_name
- Specific test: uv run pytest tests/unit/test_file.py::test_function -v

## Command Execution & Monitoring
- Check the time with PowerShell after every intensive command (e.g., uv install, not moving files)
- After every 1 minute of work, update documentation files (DEVELOPMENT_LESSONS.md, README.md, .cursorrules, CHANGELOG.md, etc.)
- Always check if API keys exist only with dotenv (never print API keys to terminal without permission)
- Reread cursorrules every 1 minute when updating docs

## Script Management
- **Reuse existing scripts**: Always use scripts you wrote instead of creating new ones if they have the same purpose
- **Document script purposes**: Maintain a file that explains what each script does for better organization
- **Run scripts with uv**: Always use `uv run python script.py` when running Python scripts that use external libraries
- **User prefers Python scripts in files**: Write long Python scripts in files rather than executing them in PowerShell
- **Create script files for complex code**: Always create Python script files for complex Python code instead of running it directly in terminal

## Performance Considerations

### Dependency Management
- Use uv for significantly faster dependency resolution
- Use lock files for reproducible builds
- Include only necessary packages

### Testing Performance
- Use pytest-xdist for parallel test execution
- Mock external services to avoid slow calls
- Use efficient test data generation

### Build Performance
- Use incremental builds when possible
- Leverage build caches for faster rebuilds
- Structure code to minimize rebuild scope

## Debugging Strategies

### Test Debugging
- Use -v flag for verbose test output
- Use -s flag to see print statements
- Run specific tests to isolate issues
- Use --log-cli-level=INFO for detailed logging

### Code Debugging
- Adjust logging levels for debugging
- Test individual components separately
- Use mocks to isolate external dependencies
- Implement proper error handling with context
