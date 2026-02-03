# Contributing Guidelines

## Code of Conduct

This project is committed to providing a welcoming and inspiring community for all. Please be respectful and constructive.

## How to Contribute

### 1. Fork the Repository

```bash
git clone https://github.com/yourusername/azure-vm-management.git
cd azure-vm-management
```

### 2. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

### 3. Make Changes

- Write clean, readable code
- Follow the project's code style (Black/Flake8)
- Add docstrings to new functions
- Include type hints for function parameters

### 4. Add Tests

```bash
# Create tests in tests/unit/ or tests/integration/
# Run tests locally
make test
```

### 5. Commit Changes

```bash
git add .
git commit -m "Brief description of changes"
```

### 6. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then open a PR on GitHub with a clear description of changes.

## Code Style

- **Python**: Use Black (line length: 100)
- **Formatting**: Run `make format` before committing
- **Linting**: Ensure `make lint` passes

## Testing Requirements

- Unit tests required for new features
- Minimum 80% code coverage
- All tests must pass on CI

## Documentation

- Update README.md if adding features
- Add docstrings to public functions
- Update docs/ for significant changes

## Questions?

- Check existing documentation in `docs/`
- Review similar implementations in codebase
- Open an issue for discussion

Thank you for contributing!
