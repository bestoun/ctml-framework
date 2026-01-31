# Contributing to CTML

Thank you for your interest in contributing to the CTML framework! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Create a new branch for your feature or bug fix
4. Make your changes
5. Test your changes thoroughly
6. Submit a pull request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/ctml-framework.git
cd ctml-framework

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run tests
pytest tests/
```

## Code Style

- Follow PEP 8 guidelines for Python code
- Use meaningful variable and function names
- Add docstrings to all public functions and classes
- Keep functions focused and concise
- Write unit tests for new features

## Testing

All contributions should include appropriate tests:

- Unit tests for individual components
- Integration tests for component interactions
- End-to-end tests for complete workflows

Run the test suite before submitting:

```bash
pytest tests/ -v
```

## Documentation

Update documentation when adding new features:

- Add docstrings to new functions and classes
- Update relevant documentation files in `docs/`
- Add examples if appropriate
- Update README.md if needed

## Pull Request Process

1. Ensure all tests pass
2. Update documentation as needed
3. Add a clear description of your changes
4. Reference any related issues
5. Wait for review and address feedback

## Code Review

All submissions require review before merging. Reviewers will check:

- Code quality and style
- Test coverage
- Documentation completeness
- Compatibility with existing code

## Reporting Issues

When reporting issues, please include:

- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Relevant error messages or logs

## Feature Requests

Feature requests are welcome! Please:

- Check if the feature already exists or is planned
- Provide a clear use case
- Explain how it benefits the project
- Be open to discussion and feedback

## Questions?

Feel free to open an issue for questions or discussions about contributing.

Thank you for helping improve CTML!
