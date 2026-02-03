# Project Structure Summary

## Overview

This is a production-ready Azure VM Management project with complete documentation and CI/CD setup.

## Directory Structure

```
azure-vm-management/
│
├── .github/
│   ├── copilot-instructions.md    # AI Agent guidelines
│   └── workflows/
│       └── ci.yml                 # GitHub Actions CI/CD
│
├── src/                           # Source code
│   ├── __init__.py               # CLI entry point
│   ├── vm_manager.py             # Core VM operations
│   ├── config.py                 # Configuration management
│   ├── monitoring.py             # Metrics & diagnostics
│   └── cli.py                    # Command-line interface
│
├── tests/                         # Test suite
│   ├── conftest.py               # Pytest fixtures & mocks
│   ├── unit_test.py              # VM Manager tests
│   ├── integration_test.py        # Azure integration tests
│   └── test_monitoring.py         # Monitoring tests
│
├── docs/                          # Documentation
│   ├── SETUP.md                  # Installation & setup guide
│   ├── CONFIG.md                 # Configuration reference
│   ├── TROUBLESHOOTING.md        # Troubleshooting guide
│   ├── API.md                    # API documentation
│   └── README.md                 # Main documentation (in root)
│
├── config/
│   └── config.example.yml        # Configuration template
│
├── Makefile                       # Build & run commands
├── README.md                      # Project overview
├── CONTRIBUTING.md               # Contribution guidelines
├── LICENSE                        # MIT License
├── requirements.txt              # Python dependencies
├── setup.py                      # Package setup
├── .env.example                  # Environment template
├── .gitignore                    # Git ignore rules
└── .flake8                       # Linter configuration
```

## Key Files

| File | Purpose | Key Content |
|------|---------|------------|
| `README.md` | Project overview | Features, quick start, documentation links |
| `.github/copilot-instructions.md` | AI agent guidelines | Architecture, patterns, common tasks |
| `src/vm_manager.py` | Core VM operations | VMManager class with CRUD operations |
| `Makefile` | Build commands | test, lint, format, docs targets |
| `requirements.txt` | Dependencies | All Python packages needed |
| `docs/SETUP.md` | Installation guide | Step-by-step setup instructions |
| `docs/CONFIG.md` | Configuration | Environment variables, YAML configs |
| `docs/API.md` | API reference | Function signatures and examples |
| `docs/TROUBLESHOOTING.md` | Common issues | Diagnostics and solutions |

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/azure-vm-management.git
cd azure-vm-management
```

### 2. Install Dependencies

```bash
make install-dev
```

### 3. Configure Azure

```bash
az login
# Create .env file with your Azure credentials
cp .env.example .env
# Edit .env with your subscription and resource group
```

### 4. Run Tests

```bash
make test
```

### 5. Start Using

```bash
# List available commands
python -m src

# Create a VM
python -m src create --name my-vm --os ubuntu
```

## Available Commands

```bash
make help              # Show all available commands
make install           # Install dependencies
make install-dev       # Install dev dependencies + tools
make test              # Run all tests
make test-unit         # Run unit tests only
make test-integration  # Run integration tests
make lint              # Check code quality
make format            # Auto-format code
make clean             # Remove build artifacts
make docs              # Generate documentation
make run-dev           # Run development server
```

## Development Workflow

1. **Create a feature branch**: `git checkout -b feature/my-feature`
2. **Make changes** and add tests
3. **Run tests**: `make test`
4. **Run linter**: `make lint`
5. **Format code**: `make format`
6. **Commit**: `git commit -m "Add feature"`
7. **Push and create PR**: `git push origin feature/my-feature`

## Documentation

- **Setup**: See `docs/SETUP.md` for installation and configuration
- **API**: See `docs/API.md` for complete function reference
- **Configuration**: See `docs/CONFIG.md` for all options
- **Troubleshooting**: See `docs/TROUBLESHOOTING.md` for common issues
- **Contributing**: See `CONTRIBUTING.md` for contribution guidelines

## Main Components

### VM Manager (`src/vm_manager.py`)
- `create_vm()`: Create new virtual machines
- `list_vms()`: List all VMs
- `start_vm()`: Start a VM
- `stop_vm()`: Stop a VM
- `delete_vm()`: Delete a VM
- `get_vm_status()`: Get VM status

### Monitoring (`src/monitoring.py`)
- `MetricsCollector`: Collect performance metrics (CPU, memory, disk, network)
- `DiagnosticChecker`: Run diagnostic checks (connectivity, agent, disk)

### Configuration (`src/config.py`)
- Load from environment variables
- Load from JSON/YAML files
- Type-safe configuration access

## CI/CD

The project includes GitHub Actions workflows in `.github/workflows/`:
- **ci.yml**: Runs tests and builds on every push/PR
  - Tests on Python 3.9, 3.10, 3.11
  - Runs linters
  - Generates coverage reports
  - Builds package distribution

## Project Information

- **Language**: Python 3.9+
- **License**: MIT
- **Azure SDK**: Latest (compute, network, monitor, resource)
- **Testing**: Pytest with fixtures and mocks
- **Code Quality**: Black, Flake8, MyPy
- **CI/CD**: GitHub Actions

## Next Steps

1. Update repository URL in README and CONTRIBUTING
2. Configure git user:
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```
3. Push to your GitHub repository
4. Configure branch protection rules
5. Add team members as collaborators
6. Start developing!

## Support

For questions or issues:
- Check the documentation in `docs/`
- Review existing tests for examples
- Open an issue on GitHub
- Follow contribution guidelines in CONTRIBUTING.md
