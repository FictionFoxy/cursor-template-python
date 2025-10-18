# Quick Start Guide

This guide will get you up and running with the Python Template Project in minutes.

## Prerequisites

- Python 3.12 or higher
- [UV package manager](https://docs.astral.sh/uv/)

## Installation

1. **Clone or copy this template:**
   ```bash
   git clone <your-repo-url>
   cd python-template
   ```

2. **Run the automated setup:**
   ```bash
   python setup.py
   ```

3. **That's it!** The setup script will:
   - Check requirements
   - Create necessary directories
   - Set up environment files
   - Install dependencies
   - Configure pre-commit hooks
   - Run initial tests

## Quick Commands

```bash
# Run tests
uv run pytest

# Format code
uv run black src/ tests/

# Lint code
uv run ruff check src/ tests/

# Type check
uv run mypy src/

# Run the application
uv run python -m python_template.main
```

## Customization

1. **Update project metadata** in `pyproject.toml`:
   - Change project name, description, author
   - Update URLs and repository information

2. **Configure environment** in `.env`:
   - Copy from `env.template`
   - Update with your specific values

3. **Add your code**:
   - Replace example files in `src/python_template/`
   - Add your implementation

4. **Update documentation**:
   - Modify `README.md` with your project details
   - Update `CHANGELOG.md` with your project history

## Development Workflow

1. **Make changes** to your code
2. **Run tests**: `uv run pytest`
3. **Check code quality**: `uv run pre-commit run --all-files`
4. **Commit changes**: `git commit -m "Your message"`
5. **Push to repository**: `git push origin your-branch`

## Need Help?

- Check the [README.md](README.md) for detailed documentation
- Look at [CHANGELOG.md](CHANGELOG.md) for version history
- Review the example test in `tests/unit/test_example.py`
- Run `make help` for all available commands

## Next Steps

1. Replace placeholder content with your actual project details
2. Add your specific dependencies to `pyproject.toml`
3. Implement your core functionality
4. Write comprehensive tests
5. Set up your CI/CD pipeline
6. Deploy your application

Happy coding! 🚀
