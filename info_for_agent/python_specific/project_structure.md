# Project Structure and Organization Guidelines

## Project Structure Standards
- Always organize projects in their own dedicated folders
- Avoid duplicate directory structures (e.g., project/project/src/)
- Create self-contained projects with clear separation of concerns
- Avoid creating nested project directories
- Maintain single source of truth for project files
- Use clear, consistent naming conventions
- Separate source code, tests, data, and scripts

## Recommended Project Structure
```
project-name/
├── pyproject.toml          # Modern Python configuration
├── README.md              # Documentation
├── CHANGELOG.md           # Version tracking
├── LICENSE                # License file (required)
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

## Essential Files List
- LICENSE (Required for build systems)
- env.template (For easy environment setup)
- setup.py (For automated project setup)
- conftest.py (For shared test fixtures)
- .gitignore (For proper version control)
- pyproject.toml (For modern Python project configuration)

## Project Setup Checklist
1. Create project directory structure
2. Initialize pyproject.toml with proper metadata
3. Create LICENSE file
4. Set up .gitignore
5. Create environment template
6. Implement core functionality
7. Write comprehensive tests
8. Create documentation
9. Set up development tools (linting, formatting, etc.)

## Package Management Preferences
- Always use uv instead of npm/pip for Python projects
- Always use pnpm instead of npm for Node.js projects
- Prefer modern package managers over legacy ones

## Git Workflow
- Main git branch is main, not master
- Always work on branches that come out of dev
- Always ask before merging to dev

## Project Planning
- Always try to guess and then ask for confirmation if project is for one-and-done or long-term
- Try to use SOLID principles in all code

## File System Considerations
- **Spaces in directory paths**: Avoid spaces in project directory paths as they can cause file creation issues on Windows
- **Python file creation on Windows**: Some environments may have restrictions on file creation - use existing directories like `data/output/` as workaround
- **Path handling**: Always use `pathlib.Path` for cross-platform path handling
- **Windows Defender blocking**: Windows Defender may block Python file creation in Downloads folder - configure exclusions or move project to Documents/Desktop
- **File creation permissions**: If Python cannot create files, check Windows Defender exclusions and folder permissions
- **Debug/temp files organization**: Create a `debug/` folder for temporary test files with descriptive names (e.g., `test_csv_writing.py`, `test_api_connection.py`)
