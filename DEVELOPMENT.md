# PuTTY-Manager Development Guide

Welcome to the PuTTY-Manager development environment! This guide will help you get started with contributing to the project.

## 🚀 Quick Setup

### 1. Fork & Clone
```bash
# Fork the repository on GitHub, then:
git clone https://github.com/YOUR_USERNAME/PuTTY-Manager.git
cd PuTTY-Manager
```

### 2. Development Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Verify Installation
```bash
# Run system tests
python test_system.py
python test_import.py
python test_workflow.py
```

## 📁 Project Structure

```
PuTTY-Manager/
├── 📤 Core Export/Import
│   ├── putty_config_exporter.py    # Main export functionality
│   ├── putty_config_importer.py    # Main import functionality
│   └── run_export.py               # Simple runner script
│
├── 🖥️ User Interfaces
│   ├── export_putty_config.bat     # Windows export GUI
│   └── import_putty_config.bat     # Windows import GUI
│
├── 🧪 Testing
│   ├── test_system.py              # System compatibility tests
│   ├── test_import.py              # Import functionality tests
│   └── test_workflow.py            # End-to-end workflow tests
│
├── 📚 Documentation
│   ├── README.md                   # Main project documentation
│   ├── CONTRIBUTING.md             # Contribution guidelines
│   ├── CHANGELOG.md               # Version history
│   ├── SECURITY.md                # Security policy
│   └── docs/                       # Additional documentation
│
├── ⚙️ Configuration
│   ├── .env                        # Environment variables template
│   ├── requirements.txt            # Python dependencies
│   ├── setup.py                   # Package configuration
│   └── .gitignore                 # Git ignore rules
│
├── 🔧 GitHub Integration
│   └── .github/
│       ├── ISSUE_TEMPLATE/         # Issue templates
│       └── pull_request_template.md # PR template
│
└── 📄 Legal
    └── LICENSE                     # MIT License
```

## 🔧 Development Commands

### Testing
```bash
# Run all tests
python test_system.py && python test_import.py && python test_workflow.py

# Test individual components
python test_system.py          # System compatibility
python test_import.py           # Import functionality
python test_workflow.py        # Complete workflow

# Manual testing
python putty_config_exporter.py --help
python putty_config_importer.py --help
```

### Linting and Formatting
```bash
# Install development dependencies
pip install black flake8 mypy

# Format code
black *.py

# Check style
flake8 *.py

# Type checking
mypy *.py
```

## 🎯 Common Development Tasks

### Adding New Export Features
1. **Extend PuTTYConfigExporter class** in `putty_config_exporter.py`
2. **Add registry reading logic** for new configuration type
3. **Update text/JSON output formatting**
4. **Add tests** in `test_system.py` or create new test file
5. **Update documentation** in README.md

### Adding New Import Features  
1. **Extend PuTTYConfigImporter class** in `putty_config_importer.py`
2. **Add registry writing logic** for new configuration type
3. **Update parsing logic** for text/JSON input
4. **Add tests** in `test_import.py`
5. **Update documentation** in README.md

### Improving User Interfaces
1. **Windows batch files** - Update `export_putty_config.bat` or `import_putty_config.bat`
2. **Command-line options** - Modify argparse sections in main scripts
3. **Error messages** - Improve user-facing error handling
4. **Help text** - Update docstrings and help messages

## 📋 Coding Standards

### Code Style
- **PEP 8** compliance required
- **Type hints** for all function signatures
- **Docstrings** for all public functions and classes
- **Meaningful variable names**
- **Error handling** with appropriate logging

### Example Function:
```python
def export_ssh_host_keys(self) -> Dict[str, str]:
    """
    Export SSH host keys from PuTTY registry.
    
    Returns:
        Dictionary containing SSH host keys with key names as keys
        and formatted key data as values.
        
    Raises:
        RegistryError: If unable to access host keys registry
    """
    self.logger.info("Exporting SSH host keys...")
    
    try:
        host_keys_path = f"{self.putty_registry_path}\\SshHostKeys"
        return self._read_registry_key(winreg.HKEY_CURRENT_USER, host_keys_path)
    except Exception as e:
        self.logger.error(f"Failed to export SSH host keys: {e}")
        raise RegistryError(f"Unable to access host keys: {e}") from e
```

### Testing Requirements
- **Unit tests** for all new functions
- **Integration tests** for component interactions
- **System tests** for full workflows
- **Error condition testing**
- **Cross-platform considerations** (where applicable)

## 🔍 Debugging

### Log Files
- `putty_export.log` - Export operation logs
- `putty_import.log` - Import operation logs

### Debug Mode
```bash
# Enable debug logging
python putty_config_exporter.py --verbose
python putty_config_importer.py --verbose

# Or set environment variable
set LOG_LEVEL=DEBUG
```

### Registry Inspection
```python
# Manual registry inspection
import winreg

def inspect_putty_registry():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"SOFTWARE\SimonTatham\PuTTY") as key:
            # Enumerate subkeys
            i = 0
            while True:
                try:
                    subkey = winreg.EnumKey(key, i)
                    print(f"Found subkey: {subkey}")
                    i += 1
                except OSError:
                    break
    except FileNotFoundError:
        print("PuTTY registry key not found")
```

## 🚀 Release Process

### Version Bumping
1. **Update version** in `setup.py`
2. **Update CHANGELOG.md** with new features/fixes
3. **Tag release** in git: `git tag v1.1.0`
4. **Push tags**: `git push origin --tags`

### Distribution
```bash
# Build distribution packages
python setup.py sdist bdist_wheel

# Upload to PyPI (when ready)
pip install twine
twine upload dist/*
```

## 🤝 Contribution Workflow

1. **Create feature branch**: `git checkout -b feature/my-feature`
2. **Make changes** and add tests
3. **Run all tests** to ensure nothing breaks
4. **Commit changes**: `git commit -m "Add amazing feature"`
5. **Push branch**: `git push origin feature/my-feature`
6. **Create Pull Request** on GitHub
7. **Address review feedback** if needed
8. **Merge** when approved

## 🆘 Getting Help

- 📖 **Documentation**: Check README.md and code docstrings
- 💬 **Discussions**: Use GitHub Discussions for questions
- 🐛 **Issues**: Create GitHub issues for bugs
- 📧 **Direct Contact**: Email maintainers for urgent matters

## 🏆 Recognition

Contributors are recognized in:
- GitHub contributors graph
- README.md contributors section
- Release notes for major contributions
- Special mentions for significant features

---

**Happy coding! 🎉**

*Thank you for contributing to PuTTY-Manager and making SSH configuration management easier for everyone.*