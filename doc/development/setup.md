# Development Setup Guide

This guide will help you set up your development environment for Rite.

## Prerequisites

-   **Python**: 3.11 or newer (uv can install it for you)
-   **Git**: For version control
-   **uv**: 0.13 or newer
-   **Docker**: Optional, for Dev Container

## Initial Setup

### 1. Clone Repository

```bash
git clone https://github.com/scape-agency/rite.git
cd rite
```

### 2. Install uv

If you don't have uv installed:

```bash
# Linux, macOS, Windows (WSL)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Verify installation
uv --version
```

### 3. Install Dependencies

```bash
# Install all dependencies including dev and doc tools (from uv.lock)
uv sync

# Verify installation
uv run python -c "import rite; print(rite.__version__)"
```

### 4. Set Up Pre-commit Hooks

```bash
# Install pre-commit hooks
uv run pre-commit install --install-hooks
uv run pre-commit install --hook-type commit-msg

# Test hooks
uv run pre-commit run --all-files
```

## Development Tools

All development tools are pre-configured:

### Code Formatting

-   **Black**: Code formatter (79 char line length)
-   **isort**: Import sorter (Black-compatible)

```bash
# Format code
make format

# Check formatting
make format-check
```

### Linting

-   **Flake8**: PEP8 linting
-   **Pylint**: Static code analysis

```bash
# Lint code
make lint

# Or individually
uv run flake8 src/
uv run pylint src/
```

### Type Checking

-   **Mypy**: Static type checker

```bash
# Type check
make type-check

# Or directly
uv run mypy src/
```

### Security

-   **Bandit**: Security vulnerability scanner

```bash
# Security scan
make security

# Or directly
uv run bandit -r src/ -c pyproject.toml
```

### Testing

-   **Pytest**: Test framework
-   **Coverage**: Code coverage measurement

```bash
# Run tests
make test

# Run with coverage
make coverage

# Run specific test
uv run pytest tst/path/to/test.py

# Run with markers
uv run pytest -m unit
uv run pytest -m integration
```

## Configuration Files

All tools have dedicated configuration files:

| Tool         | Config File               | Location       |
| ------------ | ------------------------- | -------------- |
| Black        | `pyproject.toml`          | `[tool.black]` |
| isort        | `.isort.cfg`              | Root           |
| Flake8       | `.flake8`                 | Root           |
| Pylint       | `.pylintrc`               | Root           |
| Mypy         | `mypy.ini`                | Root           |
| Pytest       | `pytest.ini`              | Root           |
| Coverage     | `.coveragerc`             | Root           |
| Tox          | `tox.ini`                 | Root           |
| Pre-commit   | `.pre-commit-config.yaml` | Root           |
| EditorConfig | `.editorconfig`           | Root           |

See [Configuration Philosophy](configuration.md) for details.

## IDE Setup

### VS Code (Recommended)

The repository includes comprehensive VS Code settings:

```bash
# Open in VS Code
code .
```

Recommended extensions are automatically suggested:

-   Python
-   Pylance
-   Black Formatter
-   isort
-   Flake8
-   Pylint
-   GitHub Copilot
-   GitLens
-   Coverage Gutters

Settings are pre-configured in:

-   `.vscode/settings.json` - IDE settings
-   `.vscode/launch.json` - Debug configurations
-   `.vscode/tasks.json` - Task definitions
-   `.vscode/snippets.code-snippets` - Code snippets

### Dev Container

For a complete, containerized development environment:

1. Install Docker Desktop
2. Install VS Code Dev Containers extension
3. Open Command Palette: "Dev Containers: Reopen in Container"
4. Wait for container to build (first time only)

See the [Dev Container documentation](https://github.com/scape-agency/rite/tree/main/.devcontainer) for details.

## Makefile Commands

All common tasks are available via Make:

```bash
# Show all commands
make help

# Development
make dev              # Install dev dependencies
make verify           # Verify tool installation

# Code Quality
make format           # Format code
make format-check     # Check formatting
make lint             # Lint code
make type-check       # Type check
make security         # Security scan
make check            # Run all checks

# Testing
make test             # Run tests
make coverage         # Run with coverage
make tox              # Test multiple environments

# Other
make clean            # Clean build artifacts
make quick            # Format and lint
make ci               # Run all CI checks
make docs             # Build documentation
make hooks-install    # Install git hooks
make version          # Show version
make docker-build     # Build Docker image
```

## Verification

Verify your setup is correct:

```bash
# Run automated verification
uv run python bin/verify_tools.py

# Or manually check each tool
uv run black --version
uv run isort --version
uv run flake8 --version
uv run pylint --version
uv run mypy --version
uv run pytest --version
uv run coverage --version
```

## Environment Variables

Create a `.env` file (optional):

```bash
# Copy example
cp .env.example .env

# Edit as needed
PYTHONPATH=src
RITE_ENV=development
RITE_DEBUG=true
```

## Troubleshooting

### uv Installation Issues

```bash
# Clear cache
uv cache clean

# Reinstall
uv sync --reinstall
```

### Python Version Issues

```bash
# Show the environment's Python
uv run python --version

# Use a specific Python (recreates .venv)
uv sync --python 3.11
uv sync --python 3.12
uv sync --python 3.13
uv sync --python 3.14

# Pin the default Python for this checkout
uv python pin 3.14
```

### Pre-commit Hook Issues

```bash
# Reinstall hooks
uv run pre-commit uninstall
uv run pre-commit install --install-hooks

# Update hooks
uv run pre-commit autoupdate

# Clean and reinstall
uv run pre-commit clean
uv run pre-commit install --install-hooks
```

### Permission Issues

On Linux/macOS:

```bash
# Fix permissions
chmod +x bin/*.sh
chmod +x bin/*.py
```

## Workflows

### Daily Development

```bash
# 1. Pull latest changes
git pull origin dev

# 2. Create feature branch
git checkout -b feat/my-feature

# 3. Make changes and test
make quick          # Format and lint
make test           # Run tests

# 4. Commit (pre-commit runs automatically)
git add .
git commit -m "feat(module): Add new feature"

# 5. Push and create PR
git push origin feat/my-feature
```

### Before Committing

```bash
# Run all checks
make check

# Or individually
make format        # Format code
make lint          # Lint
make type-check    # Type check
make security      # Security scan
make test          # Tests
```

### Multi-Environment Testing

```bash
# Test on all Python versions
make tox

# Test specific environment
uv run tox -e py311
uv run tox -e py312
uv run tox -e py313
```

## Next Steps

-   Read [Contributing Guide](https://github.com/scape-agency/rite/blob/main/CONTRIBUTING.md)
-   Review [Code Style Guidelines](code-style.md)
-   Check [AI Instructions](ai-instructions.md)
-   Explore [API Reference](../api/index.md)

## Resources

-   [uv Documentation](https://docs.astral.sh/uv/)
-   [Pre-commit Documentation](https://pre-commit.com/)
-   [Pytest Documentation](https://docs.pytest.org/)
-   [Black Documentation](https://black.readthedocs.io/)
-   [Mypy Documentation](https://mypy.readthedocs.io/)
