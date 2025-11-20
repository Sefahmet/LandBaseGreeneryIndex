# Contributing to LandBase Greenery Index

Thank you for your interest in contributing to the LandBase Greenery Index project! This document provides guidelines for contributing to the project.

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [How to Contribute](#how-to-contribute)
4. [Development Setup](#development-setup)
5. [Coding Standards](#coding-standards)
6. [Testing](#testing)
7. [Pull Request Process](#pull-request-process)
8. [Reporting Bugs](#reporting-bugs)
9. [Suggesting Enhancements](#suggesting-enhancements)

## Code of Conduct

This project adheres to a code of conduct that all contributors are expected to follow:

- Be respectful and inclusive
- Welcome newcomers and help them get started
- Focus on what is best for the community
- Show empathy towards other community members

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/LandBaseGreeneryIndex.git
   cd LandBaseGreeneryIndex
   ```
3. Create a branch for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## How to Contribute

There are many ways to contribute:

- **Bug Reports:** Report bugs through GitHub Issues
- **Feature Requests:** Suggest new features or improvements
- **Code Contributions:** Submit pull requests with bug fixes or new features
- **Documentation:** Improve or add to the documentation
- **Testing:** Help test new features and report issues
- **Examples:** Create example use cases and tutorials

## Development Setup

1. Install Python 3.7 or higher

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install development dependencies (optional):
   ```bash
   pip install black flake8 pytest mypy
   ```

4. Verify your setup:
   ```bash
   python main.py --help
   ```

## Coding Standards

### Python Style Guide

We follow PEP 8 with some modifications:

- **Line Length:** Maximum 88 characters (Black default)
- **Indentation:** 4 spaces
- **Quotes:** Use double quotes for strings
- **Naming Conventions:**
  - Classes: `PascalCase`
  - Functions/Methods: `snake_case`
  - Constants: `UPPER_SNAKE_CASE`
  - Private methods: `_leading_underscore`

### Code Formatting

Use Black for code formatting:
```bash
black src/ main.py greenery_scorer.py
```

### Linting

Use flake8 for linting:
```bash
flake8 src/ main.py greenery_scorer.py --max-line-length=88
```

### Type Hints

Add type hints to function signatures:
```python
def process_data(input_path: str, output_path: str) -> bool:
    """Process data from input to output."""
    pass
```

### Docstrings

Use Google-style docstrings:
```python
def example_function(param1: str, param2: int) -> bool:
    """
    Brief description of the function.

    Longer description if needed, explaining what the function does,
    any important details, etc.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value

    Raises:
        ValueError: When parameter is invalid
    """
    pass
```

## Testing

### Running Tests

Currently, testing is done through example scripts. In the future:

```bash
pytest tests/
```

### Writing Tests

When adding new features, include tests:

```python
def test_your_feature():
    """Test description."""
    # Arrange
    input_data = setup_test_data()
    
    # Act
    result = your_feature(input_data)
    
    # Assert
    assert result == expected_value
```

## Pull Request Process

1. **Update Documentation:** Ensure all documentation is updated

2. **Test Your Changes:** Verify your changes work correctly

3. **Follow Coding Standards:** Format and lint your code

4. **Write Clear Commit Messages:**
   ```
   feat: add new feature X
   fix: resolve issue with Y
   docs: update README with Z
   refactor: improve code structure in module A
   ```

5. **Create Pull Request:**
   - Provide a clear title and description
   - Reference any related issues
   - Explain what changes were made and why

6. **Respond to Feedback:** Address review comments promptly

### Commit Message Convention

We use conventional commits:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes (formatting, etc.)
- `refactor:` Code refactoring
- `test:` Adding or updating tests
- `chore:` Maintenance tasks

Example:
```
feat: add buffer distance analysis for green spaces

- Implement buffer-based scoring algorithm
- Add configuration option for buffer radius
- Update documentation with new feature
```

## Reporting Bugs

When reporting bugs, include:

1. **Description:** Clear description of the bug
2. **Steps to Reproduce:** Detailed steps to recreate the issue
3. **Expected Behavior:** What you expected to happen
4. **Actual Behavior:** What actually happened
5. **Environment:**
   - OS and version
   - Python version
   - Package versions
6. **Sample Data:** If possible, provide sample data (or description)
7. **Error Messages:** Complete error messages and stack traces

### Bug Report Template

```markdown
**Description:**
Brief description of the bug

**Steps to Reproduce:**
1. Step 1
2. Step 2
3. Step 3

**Expected Behavior:**
What should happen

**Actual Behavior:**
What actually happens

**Environment:**
- OS: [e.g., macOS 12.0, Ubuntu 20.04]
- Python version: [e.g., 3.9.5]
- Package versions: [from pip freeze]

**Error Messages:**
```
[Paste error messages here]
```

**Additional Context:**
Any other relevant information
```

## Suggesting Enhancements

When suggesting enhancements:

1. **Use Case:** Explain the use case and why it's valuable
2. **Proposed Solution:** Describe your proposed solution
3. **Alternatives:** Mention alternative solutions you've considered
4. **Examples:** Provide examples if applicable
5. **Backwards Compatibility:** Consider impact on existing features

### Enhancement Proposal Template

```markdown
**Feature Description:**
Brief description of the proposed feature

**Use Case:**
Explain who would benefit and how

**Proposed Implementation:**
Describe how it could be implemented

**Alternatives Considered:**
Other approaches you've thought about

**Additional Context:**
Mockups, examples, references, etc.
```

## Areas for Contribution

### High Priority

- Unit tests for core modules
- Integration tests
- Weighted scoring system
- Buffer-based green space analysis
- Performance optimization for large datasets

### Medium Priority

- Additional export formats (CSV, GeoJSON)
- Web interface
- Visualization tools
- Batch processing improvements
- Configuration file support

### Documentation

- More usage examples
- Video tutorials
- Case studies
- API documentation
- Translation to other languages

## Questions?

If you have questions:

1. Check existing documentation
2. Search through GitHub Issues
3. Open a new issue with the "question" label
4. Be patient and respectful

## Recognition

Contributors will be recognized in:

- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to LandBase Greenery Index! 🌳