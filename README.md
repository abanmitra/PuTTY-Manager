# PuTTY-Manager

A comprehensive Python tool for exporting and importing PuTTY configurations including sessions, SSH tunnels, host keys, and other settings. Migrate your PuTTY settings between computers with ease!

[![License: Custom](https://img.shields.io/badge/License-Custom%20Open%20Source-blue.svg)](./LICENSE)
[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)](https://github.com/yourusername/PuTTY-Manager)
[![GitHub release](https://img.shields.io/github/release/yourusername/PuTTY-Manager.svg)](https://github.com/yourusername/PuTTY-Manager/releases)
[![GitHub issues](https://img.shields.io/github/issues/yourusername/PuTTY-Manager.svg)](https://github.com/yourusername/PuTTY-Manager/issues)

## 📋 Features

### Export Features
- **Complete Configuration Export**: Exports all PuTTY settings from Windows registry
- **Session Management**: Detailed export of all saved sessions with categorized settings
- **Tunnel Configuration**: Extracts and documents SSH tunnel and port forwarding settings
- **SSH Host Keys**: Exports all stored SSH host keys
- **Self-Explanatory Output**: Generates human-readable reports with clear headers and descriptions
- **Multiple Output Formats**: Supports both text and JSON export formats

### Import Features
- **Configuration Restoration**: Import configurations from exported JSON or text files
- **Selective Import**: Choose specific sessions or configuration types to import
- **Automatic Backup**: Creates backup of existing configurations before import
- **Overwrite Protection**: Option to preserve existing sessions during import
- **Cross-PC Migration**: Migrate PuTTY settings between different computers
- **Preview Mode**: Preview what will be imported without making changes

### General Features
- **Configurable Logging**: Comprehensive logging with configurable levels
- **Environment Configuration**: Flexible configuration through environment variables
- **Error Handling**: Robust error handling and recovery
- **Cross-Session Analysis**: Analyzes tunnel configurations across multiple sessions

## 🚀 Quick Start

### Prerequisites

- Windows operating system (required for registry access)
- Python 3.7 or higher
- PuTTY installed and configured

### Installation

1. **Clone or download the project files**
2. **Install dependencies**:
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configure environment (optional)**:
   - Copy `.env` file to customize settings
   - Modify logging levels, output directories, etc.

### Basic Usage

**Export Configuration:**
```powershell
# Simple export with default settings
python putty_config_exporter.py

# Specify custom output file
python putty_config_exporter.py --output my_putty_backup.txt

# Generate both text and JSON formats
python putty_config_exporter.py --json

# Enable verbose logging
python putty_config_exporter.py --verbose

# Combine options
python putty_config_exporter.py --output backup --json --verbose
```

**Import Configuration:**
```powershell
# Simple import from JSON file
python putty_config_importer.py config.json

# Import with preview first
python putty_config_importer.py config.json --preview

# Import specific sessions only
python putty_config_importer.py config.json --sessions "Server1,Server2"

# Import without overwriting existing sessions
python putty_config_importer.py config.json --no-overwrite

# Import without creating backup (faster)
python putty_config_importer.py config.json --no-backup
```

## 📁 Project Structure

```
PuTTY-Manager/
├── putty_config_exporter.py    # Main export script
├── putty_config_importer.py    # Main import script
├── requirements.txt             # Python dependencies
├── .env                        # Environment configuration
├── README.md                   # Project documentation
├── run_export.py               # Simple export runner
├── setup.py                    # Package configuration
├── test_system.py              # System verification
├── test_import.py              # Import functionality tests
├── test_workflow.py            # End-to-end workflow tests
├── export_putty_config.bat     # Windows export launcher
├── import_putty_config.bat     # Windows import launcher
├── LICENSE                     # MIT License
├── CONTRIBUTING.md             # Contribution guidelines
├── CHANGELOG.md               # Version history
├── SECURITY.md                # Security policy
├── putty_export.log            # Generated export log
└── putty_import.log            # Generated import log
```

## 🔧 Configuration

### Environment Variables

The application supports extensive configuration through the `.env` file:

```bash
# Logging
LOG_LEVEL=INFO                  # DEBUG, INFO, WARNING, ERROR, CRITICAL

# Output
OUTPUT_DIR=./exports            # Output directory
AUTO_GENERATE_JSON=false        # Auto-generate JSON alongside text

# Export Options
DECODE_SESSION_NAMES=true       # Decode URL-encoded names
GROUP_TUNNELS_SEPARATELY=true   # Extract tunnel configs separately
MASK_SENSITIVE_DATA=true        # Hide sensitive info in logs

# Security
EXPORT_PRIVATE_KEY_PATHS=true   # Include private key file paths
```

### Command Line Options

```
usage: putty_config_exporter.py [-h] [--output OUTPUT] [--json] [--verbose]

Export PuTTY configuration to text file

optional arguments:
  -h, --help            show this help message and exit
  --output OUTPUT, -o OUTPUT
                        Output file path (without extension for auto-naming)
  --json                Also export configuration as JSON file
  --verbose, -v         Enable verbose logging
```

## 📊 Output Format

### Text Report Structure

The generated text file includes:

1. **Header Section**
   - Export timestamp
   - Computer and user information
   - Exporter version

2. **Session Configurations**
   - Grouped by categories (Connection, Terminal, SSH, Authentication, etc.)
   - All settings with descriptions
   - URL-decoded session names

3. **SSH Host Keys**
   - All stored host keys with hostnames
   - Key types and fingerprints

4. **Tunnel Configurations**
   - Extracted from all sessions
   - Port forwarding rules
   - Local and remote tunnel settings

5. **Jump List**
   - Recent connections
   - Frequently used sessions

### Sample Output

```
================================================================================
                     PuTTY Configuration Export Report
================================================================================

Export Date: 2025-11-21T10:30:45.123456
Computer: WORKSTATION-PC
User: john.doe
Exporter Version: 1.0.0

------------------------------------------------------------
Session Configurations
------------------------------------------------------------
Total Sessions Found: 5

^^^^^^^^^^^^^^^^^^^
Session: Production Server
^^^^^^^^^^^^^^^^^^^

  Connection:
    HostName              = "prod.company.com"
    PortNumber            = 22 (DWORD)
    Protocol              = "ssh"
    UserName              = "admin"

  SSH:
    Cipher                = "aes"
    Compression           = 1 (DWORD)
    AgentFwd              = 1 (DWORD)

  Tunnels:
    PortForwardings       = "L3306=localhost:3306,L8080=web.internal:80"
```

### JSON Export

When using `--json` flag, a structured JSON file is also generated:

```json
{
  "export_info": {
    "timestamp": "2025-11-21T10:30:45.123456",
    "exporter_version": "1.0.0",
    "computer_name": "WORKSTATION-PC",
    "username": "john.doe"
  },
  "sessions": {
    "Production Server": {
      "HostName": "prod.company.com",
      "PortNumber": "22 (DWORD)",
      "Protocol": "ssh"
    }
  },
  "ssh_host_keys": {},
  "tunnels": {},
  "jump_list": {}
}
```

## 🛠️ Advanced Usage

### Programmatic Use

```python
from putty_config_exporter import PuTTYConfigExporter

# Create exporter instance
exporter = PuTTYConfigExporter("my_config_backup.txt")

# Export specific components
sessions = exporter.export_sessions()
host_keys = exporter.export_ssh_host_keys()
tunnels = exporter.export_tunnels()

# Generate full report
text_file, json_file = exporter.run_export(include_json=True)

# Access raw configuration data
config_data = exporter.config_data
```

### Custom Registry Paths

For non-standard PuTTY installations:

```bash
# In .env file
PUTTY_REGISTRY_PATH=SOFTWARE\MyCustom\PuTTY
```

### Filtering Large Configurations

```bash
# In .env file
MAX_SESSIONS=50                 # Limit number of sessions
EXPORT_PRIVATE_KEY_PATHS=false  # Exclude private key paths
```

## 📝 Logging

The application generates detailed logs in `putty_export.log`:

- **DEBUG**: Detailed registry operations
- **INFO**: General progress and summary statistics  
- **WARNING**: Missing registry keys or decode failures
- **ERROR**: Critical failures that prevent export

Log levels can be controlled via the `LOG_LEVEL` environment variable.

## ⚠️ Important Notes

### Registry Access
- Requires access to Windows registry (`HKEY_CURRENT_USER\SOFTWARE\SimonTatham\PuTTY`)
- No administrator privileges required for personal PuTTY configurations
- Does not modify any registry values (read-only operation)

### Data Security
- Sensitive information is masked in logs when `MASK_SENSITIVE_DATA=true`
- Private key file paths can be excluded from export
- No actual private keys are exported (only file paths)

### Compatibility
- Works with all PuTTY versions (0.60+)
- Compatible with PuTTY forks that use the same registry structure
- Supports both 32-bit and 64-bit Windows installations

## 🐛 Troubleshooting

### Common Issues

1. **"Registry key not found" warnings**
   - Normal if PuTTY sections don't exist (e.g., no saved sessions)
   - Check if PuTTY is properly installed and configured

2. **"Access denied" errors**
   - Run PowerShell as regular user (admin rights not needed)
   - Ensure PuTTY has been run at least once to create registry entries

3. **"Failed to decode string" warnings**
   - Some PuTTY strings may use non-standard encoding
   - Original encoded values are preserved in output

4. **Empty export files**
   - Verify PuTTY has saved configurations
   - Check if using portable PuTTY (which doesn't use registry)

### Debug Mode

Enable detailed debugging:

```powershell
python putty_config_exporter.py --verbose
```

Or set in `.env`:
```bash
LOG_LEVEL=DEBUG
DEBUG_MODE=true
```

## 📄 License

This project is licensed under a Custom Open Source License - see the [LICENSE](LICENSE) file for details.

### License Summary:
- ✅ **Personal use** - Freely allowed
- ✅ **Educational use** - Freely allowed
- ✅ **Modification** - Allowed for personal use
- ✅ **Study and learn** - Encouraged
- ⚠️ **Commercial use** - Requires permission (contact abanmitra@gmail.com)
- ⚠️ **Distribution** - Requires permission (contact abanmitra@gmail.com)
- ❌ **No warranty** provided
- ❌ **No liability** accepted

### Need Permission?
For commercial use or distribution, please contact: **abanmitra@gmail.com**

This project is provided as-is for educational and backup purposes. Please respect the license terms and organizational policies when using this tool.

## 🔄 Import/Export Workflow

### Complete Migration Example

**Step 1: Export from Source Computer**
```powershell
# Export everything with JSON format
python putty_config_exporter.py --output full_migration --json

# This creates:
# - full_migration_20251121_143022.txt (human-readable)
# - full_migration_20251121_143022.json (for import)
```

**Step 2: Transfer Files**
- Copy the `.json` file to your destination computer
- Use USB drive, network share, or cloud storage

**Step 3: Import on Destination Computer**
```powershell
# Preview what will be imported
python putty_config_importer.py full_migration_20251121_143022.json --preview

# Import everything (creates automatic backup)
python putty_config_importer.py full_migration_20251121_143022.json

# Or selective import
python putty_config_importer.py full_migration_20251121_143022.json --sessions "Prod,Dev,Test"
```

### Import Safety Features

- **Automatic Backup**: Creates backup of existing configuration before import
- **Preview Mode**: See what will be imported without making changes
- **Selective Import**: Choose specific sessions or components
- **Overwrite Protection**: Option to skip existing sessions
- **Rollback Support**: Backup files can be used to restore previous state

## 🚀 Batch File Launchers

For users who prefer GUI interaction:

**Export**: Double-click `export_putty_config.bat`
- Interactive menu for export options
- File selection and custom naming
- Progress feedback and results

**Import**: Double-click `import_putty_config.bat`
- File browser for configuration selection
- Import options and safety settings
- Real-time progress and validation

## 🧪 Testing Import Functionality

```powershell
# Test the import system
python test_import.py

# Test both export and import
python test_system.py
```

## 🤝 Contributing

Contributions are welcome! Please consider:

- Adding support for portable PuTTY configurations
- Enhancing cross-platform compatibility
- Adding GUI interface
- Supporting additional SSH clients
- Improving import/export validation

## 📞 Support

## 📞 Support & Community

### Getting Help
- 📖 **Documentation**: Check this README and inline code documentation
- 🐛 **Bug Reports**: [Create an issue](https://github.com/yourusername/PuTTY-Manager/issues/new?template=bug_report.md)
- 💡 **Feature Requests**: [Request a feature](https://github.com/yourusername/PuTTY-Manager/issues/new?template=feature_request.md)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/yourusername/PuTTY-Manager/discussions)
- 📧 **Contact**: [Email maintainers](mailto:contributors@putty-manager.dev)

### Contributing
We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

- 🐛 **Report bugs** and help us improve
- 💡 **Suggest features** that would be useful
- 📖 **Improve documentation** 
- 🔧 **Submit code** improvements
- 🧪 **Help with testing** on different systems

### Contributors

Thanks to all the people who have contributed to PuTTY-Manager!

<!-- This will be updated automatically by GitHub -->
<a href="https://github.com/yourusername/PuTTY-Manager/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=yourusername/PuTTY-Manager" />
</a>

## ⭐ Show Your Support

If PuTTY-Manager has been helpful to you, please consider:
- ⭐ **Starring** the repository
- 🐛 **Reporting issues** you encounter  
- 💡 **Suggesting improvements**
- 🔄 **Sharing** with colleagues who use PuTTY
- 🤝 **Contributing** to the project

## 📄 License

This project is licensed under a Custom Open Source License - see the [LICENSE](LICENSE) file for details.

### What this means:
- ✅ **Personal use** allowed
- ✅ **Educational use** allowed  
- ✅ **Modification** allowed for personal use
- ⚠️ **Commercial use** requires permission from abanmitra@gmail.com
- ⚠️ **Distribution** requires permission from abanmitra@gmail.com
- ❌ **No warranty** provided
- ❌ **No liability** accepted

**For commercial use or distribution permissions, contact: abanmitra@gmail.com**

---

**Made with ❤️ by the open source community**

*PuTTY-Manager - Making SSH configuration management simple and reliable*