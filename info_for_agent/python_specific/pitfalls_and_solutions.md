# Common Pitfalls and Solutions

## Build System Issues
- NEVER forget to create LICENSE file (causes build failures)
- Avoid incorrect package structure in pyproject.toml
- Ensure all referenced files exist before building
- Use uv sync --dev for better error messages

## Project Organization Problems
- Avoid creating nested project directories
- Maintain single source of truth for project files
- Use clear, consistent naming conventions
- Separate source code, tests, data, and scripts

## Dependency Management Issues
- Avoid hardcoding API keys or sensitive data
- Use virtual environments for all Python projects
- Pin dependency versions for reproducible builds
- Separate production and development dependencies

## Testing Issues
- Don't mix tests with source code
- Avoid slow external calls in unit tests
- Use proper test organization from project start
- Implement proper mocking strategies

## Configuration Problems
- Avoid hardcoded configuration values
- Always provide environment templates
- Validate configuration on startup
- Use proper configuration management patterns

## File System Issues
- **Spaces in directory paths**: Avoid spaces in project directory paths as they can cause file creation issues on Windows
- **Python file creation on Windows**: Some environments may have restrictions on file creation - use existing directories like `data/output/` as workaround
- **Path handling**: Always use `pathlib.Path` for cross-platform path handling
- **Windows Defender blocking**: Windows Defender may block Python file creation in Downloads folder - configure exclusions or move project to Documents/Desktop
- **File creation permissions**: If Python cannot create files, check Windows Defender exclusions and folder permissions
- **Debug/temp files organization**: Create a `debug/` folder for temporary test files with descriptive names (e.g., `test_csv_writing.py`, `test_api_connection.py`)

## Security Considerations

### API Key Management
- Never hardcode API keys in source code
- Use environment variables for all sensitive data
- Provide templates without real keys
- Validate API keys on startup
- NEVER print API keys to terminal without explicit user permission
- Always check if API keys exist before asking user to provide them
- Ask user for API keys instead of printing them when checking existence

### Runware API Pricing
- Pricing information is only received when successfully generating an image
- Pricing is not available from model search API or separate pricing endpoints
- To get actual pricing, must generate an example image and extract cost from response
- 400 Bad Request errors indicate incorrect request format, not missing pricing data
- ALWAYS use unique filenames for generated images to avoid wasting money on regenerating the same prompt/model combination
- Include timestamp, model name, and prompt hash in filename for uniqueness

### Dependency Security
- Keep dependencies updated regularly
- Use security scanning tools
- Minimize attack surface by including only necessary dependencies
- Use lock files for reproducible builds
