# Critical Rules - Most Important Guidelines

## User Preference Guidelines (HIGHEST PRIORITY)
- When the user makes specific requests or corrections, do NOT revert their changes even if they appear incorrect
- Instead, ask the user for clarification or confirmation before making changes
- Always respect user preferences and choices, even when they differ from standard practices
- If you believe the user's approach might have issues, explain the potential problems but ask for confirmation before changing anything
- NEVER run the main project without asking if user wants to finish tests first or finishing them yourself

## Safety Rules (CRITICAL)
- **NEVER use force flags without user approval**: Always ask for confirmation before using -Force, --force, or similar destructive flags in commands
- **NEVER modify .cursorrules without explicit permission**: Always ask for user approval before making any changes to the .cursorrules file
- NEVER print API keys to terminal without explicit user permission
- Always check if API keys exist before asking user to provide them
- Ask user for API keys instead of printing them when checking existence

## User Shorthand Commands
- When the user says "rem this" or "rem [something]", it means to add that information to the .cursorrules file
- This is a shorthand for "remember this" - add the specified content or rule to cursorrules

## Essential Project Requirements (NEVER FORGET)
- LICENSE file is required for build systems
- Use uv instead of pip for Python projects
- Use pnpm instead of npm for Node.js projects
- PowerShell doesn't support && operator
- Always respect user preferences and choices
- Create environment templates for easy setup
- Implement proper error handling and logging
- Use type hints throughout Python codebases
- Separate unit tests from integration tests
- Mock external dependencies in unit tests

## System Information
- The default terminal is PowerShell (pwsh)
- The && operator doesn't work in PowerShell - use separate commands or semicolons
- The user has Chocolatey package manager installed
- The user has WSL (Windows Subsystem for Linux) available

## File Finding and Search
- Use fd for finding files instead of traditional find commands
- fd is faster and more user-friendly than find
- Use fd with appropriate flags like --size, --type, --extension for filtering
- Combine fd with PowerShell commands for advanced file operations and metadata
