# Contributing to PuTTY-Manager

We love your input! We want to make contributing to PuTTY-Manager as easy and transparent as possible, whether it's:

- Reporting a bug
- Discussing the current state of the code
- Submitting a fix
- Proposing new features
- Becoming a maintainer

## 🚀 Quick Start for Contributors

1. **Fork** the repository
2. **Clone** your fork locally
3. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
4. **Make** your changes
5. **Test** your changes thoroughly
6. **Commit** your changes (`git commit -m 'Add amazing feature'`)
7. **Push** to your branch (`git push origin feature/amazing-feature`)
8. **Open** a Pull Request

## 🐛 Bug Reports

We use GitHub issues to track public bugs. Report a bug by opening a new issue.

**Great Bug Reports** tend to have:

- A quick summary and/or background
- Steps to reproduce
  - Be specific!
  - Give sample code if you can
- What you expected would happen
- What actually happens
- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)

**Example:**

```
Title: Import fails with large configuration files

Description:
When importing PuTTY configuration files larger than 50MB, the import process 
fails with a memory error.

Steps to Reproduce:
1. Export a large PuTTY configuration (50+ sessions with detailed settings)
2. Try to import using `python putty_config_importer.py large_config.json`
3. Process fails after ~30 seconds

Expected: Import should complete successfully
Actual: Process crashes with "MemoryError: Unable to allocate array"

Environment:
- Windows 10 64-bit
- Python 3.11.5
- PuTTY-Manager v1.0.0
```

## 💡 Feature Requests

Feature requests are welcome! Please provide:

- **Clear description** of the feature
- **Use cases** explaining why it would be useful
- **Implementation ideas** if you have any
- **Mockups or examples** if applicable

## 🔧 Development Setup

1. **Prerequisites:**
   ```bash
   # Python 3.7+ required
   python --version
   
   # Git for version control
   git --version
   ```

2. **Clone and setup:**
   ```bash
   git clone https://github.com/yourusername/PuTTY-Manager.git
   cd PuTTY-Manager
   
   # Create virtual environment
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # or
   source .venv/bin/activate  # macOS/Linux
   
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Run tests:**
   ```bash
   # Test the system
   python test_system.py
   python test_import.py
   python test_workflow.py
   ```

4. **Test your changes:**
   ```bash
   # Test export functionality
   python putty_config_exporter.py --help
   
   # Test import functionality  
   python putty_config_importer.py --help
   ```

## 📝 Coding Standards

### Python Code Style
- Follow **PEP 8** style guidelines
- Use **type hints** where appropriate
- Write **docstrings** for all functions and classes
- Keep functions **focused and small**
- Use **meaningful variable names**

### Code Review Checklist
- [ ] Code follows PEP 8 style guidelines
- [ ] All new code has appropriate tests
- [ ] All tests pass
- [ ] Docstrings are complete and accurate
- [ ] No sensitive information is hardcoded
- [ ] Error handling is appropriate
- [ ] Logging is used appropriately
- [ ] Performance impact is considered

### Example Code Style:

```python
def parse_registry_value(self, value_str: str) -> Tuple[Any, int]:
    """
    Parse a registry value string back to its original format and type.
    
    Args:
        value_str: String representation of registry value
        
    Returns:
        Tuple of (value, registry_type)
        
    Raises:
        ValueError: If value_str cannot be parsed
    """
    value_str = value_str.strip()
    
    # Handle DWORD values
    if value_str.endswith(' (DWORD)'):
        try:
            dword_value = int(value_str.split(' (DWORD)')[0])
            return dword_value, winreg.REG_DWORD
        except ValueError as e:
            self.logger.warning(f"Failed to parse DWORD value: {value_str}")
            raise ValueError(f"Invalid DWORD format: {value_str}") from e
    
    # ... rest of implementation
```

## 🧪 Testing Guidelines

### Types of Tests
1. **Unit Tests** - Test individual functions
2. **Integration Tests** - Test component interactions  
3. **System Tests** - Test entire workflows
4. **Regression Tests** - Prevent known issues from returning

### Test Requirements
- All new features **must** include tests
- Bug fixes **should** include regression tests
- Tests must **pass** before merging
- Test coverage should not **decrease**

### Running Tests
```bash
# Run all tests
python test_system.py && python test_import.py && python test_workflow.py

# Run specific functionality tests
python test_import.py

# Run with verbose output
python test_system.py --verbose
```

## 📚 Documentation

### Required Documentation
- **README.md** updates for new features
- **Docstrings** for all public functions/classes
- **Code comments** for complex logic
- **Usage examples** for new features

### Documentation Style
- Use **clear, concise language**
- Include **practical examples**
- Keep **up to date** with code changes
- Use **proper Markdown formatting**

## 🔐 Security Guidelines

### Security Best Practices
- **Never** commit credentials or sensitive data
- **Validate** all user inputs
- **Sanitize** registry operations
- **Use** environment variables for configuration
- **Test** for potential security vulnerabilities

### Reporting Security Issues
If you discover a security vulnerability, please send an email to the maintainers instead of using the issue tracker. Security issues will be addressed promptly.

## 🏷️ Pull Request Process

1. **Ensure** all tests pass
2. **Update** documentation as needed
3. **Add** yourself to contributors if first contribution
4. **Describe** your changes clearly in the PR description
5. **Link** any related issues
6. **Wait** for review and address feedback

### PR Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] All existing tests pass
- [ ] New tests added for new functionality
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No breaking changes introduced
```

## 🤝 Code of Conduct

### Our Pledge
We pledge to make participation in our project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, sex characteristics, gender identity and expression, level of experience, education, socio-economic status, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Our Standards
Examples of behavior that contributes to creating a positive environment include:
- Using welcoming and inclusive language
- Being respectful of differing viewpoints and experiences
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

## 💬 Getting Help

- 📖 **Documentation**: Check README.md and code docstrings
- 🐛 **Issues**: Search existing issues or create a new one
- 💡 **Discussions**: Use GitHub Discussions for general questions
- 📧 **Contact**: Reach out to maintainers for urgent matters

## 🏆 Recognition

Contributors will be recognized in:
- **README.md** contributors section
- **Release notes** for significant contributions
- **GitHub** contributors page

Thank you for contributing to PuTTY-Manager! 🎉