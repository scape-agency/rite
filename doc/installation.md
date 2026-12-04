# Installation Guide

## Requirements

-   **Python**: >=3.11
-   **Operating System**: Linux, macOS, Windows
-   **Package Manager**: pip or uv (recommended)

## Installation Methods

### Using pip (Recommended for Users)

```bash
# Install latest version
pip install rite

# Install specific version
pip install "rite==<version>"

# Upgrade to latest version
pip install --upgrade rite
```

### Using uv (Recommended for Development)

```bash
# Add to project
uv add rite

# Add specific version
uv add "rite==<version>"

# Add to a dependency group
uv add rite --group dev
```

### From Source

```bash
# Clone the repository
git clone https://github.com/scape-agency/rite.git
cd rite

# Install with uv (dev and doc groups)
uv sync

# Or install with pip
pip install -e .
```

## Verify Installation

```python
import rite

print(rite.__version__)
```

Or from command line:

```bash
python -c "import rite; print(rite.__version__)"
```

## Virtual Environment

It's recommended to use a virtual environment:

### Using venv

```bash
# Create virtual environment
python -m venv .venv

# Activate (Linux/macOS)
source .venv/bin/activate

# Activate (Windows)
.venv\\Scripts\\activate

# Install rite
pip install rite
```

### Using uv

uv creates and manages the virtual environment (`.venv`) for you:

```bash
uv sync
uv run python
```

## Docker

Use the provided Dev Container for a complete development environment:

```bash
# Open in VS Code with Dev Containers extension
# Or build manually
cd .devcontainer
docker-compose build
docker-compose up
```

See the [Dev Container documentation](https://github.com/scape-agency/rite/tree/main/.devcontainer) for details.

## Troubleshooting

### Python Version Issues

Ensure you have Python 3.12 or higher:

```bash
python --version
```

If you have multiple Python versions:

```bash
python3.12 -m pip install rite
```

### Permission Errors

On Linux/macOS, you might need to use `--user`:

```bash
pip install --user rite
```

Or use a virtual environment (recommended).

### uv Issues

If uv is not found:

```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Add to PATH
export PATH="$HOME/.local/bin:$PATH"
```

## Next Steps

-   [Quick Start Guide](getting-started.md)
-   [API Reference](api/index.md)
-   [Examples](examples.md)
