# Security Policy

## Supported Versions

We provide security updates for the following versions:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | ✅ Yes             |

## Reporting a Vulnerability

The PuTTY-Manager team takes security seriously. If you believe you have found a security vulnerability, please report it responsibly.

### How to Report

**Please do NOT report security vulnerabilities through public GitHub issues.**

Instead, please send an email to the project maintainers with:
- Description of the vulnerability
- Steps to reproduce the issue
- Potential impact assessment
- Suggested fix (if you have one)

### What to Expect

- **Acknowledgment**: We'll acknowledge your report within 48 hours
- **Investigation**: We'll investigate and provide an initial assessment within 1 week
- **Updates**: We'll keep you informed of our progress
- **Resolution**: We'll work to resolve critical vulnerabilities within 30 days
- **Credit**: We'll credit you in the security advisory (if desired)

### Security Considerations

#### Registry Access
- PuTTY-Manager requires read/write access to Windows registry
- Only accesses PuTTY-specific registry keys
- Creates backups before making any changes
- Validates all registry operations for safety

#### Data Handling
- Exports may contain sensitive connection information
- SSH host keys and connection details are included in exports
- Private key file paths (but not actual keys) may be exported
- Users should protect export files appropriately

#### File Operations
- Export files should be stored securely
- Import files should be validated before processing
- Temporary files are cleaned up after operations
- Log files may contain configuration details

### Best Practices for Users

1. **Secure Export Files**
   - Store export files in secure locations
   - Use appropriate file system permissions
   - Consider encryption for sensitive exports
   - Delete temporary exports when no longer needed

2. **Validate Import Files**
   - Only import files from trusted sources
   - Use preview mode to review changes before importing
   - Create backups before importing configurations
   - Verify imported configurations are correct

3. **Environment Security**
   - Keep Python and dependencies up to date
   - Use virtual environments for isolation
   - Regular malware scanning
   - Monitor system logs for unusual activity

4. **Access Control**
   - Limit access to PuTTY-Manager scripts
   - Use appropriate user permissions
   - Avoid running with elevated privileges unless necessary
   - Regularly review who has access to configuration files

### Security Features

- **Input Validation**: All user inputs are validated and sanitized
- **Safe Registry Operations**: Registry modifications use safe, validated operations
- **Backup Creation**: Automatic backups before any destructive operations
- **Error Handling**: Graceful failure with detailed logging
- **Permission Checking**: Validates required permissions before operations

### Known Security Considerations

1. **Registry Modification**: This tool modifies Windows registry, which could be exploited if the tool itself is compromised
2. **File System Access**: Export/import operations require file system access
3. **Sensitive Data**: Configuration files may contain connection credentials or sensitive hostnames
4. **Network Information**: SSH tunnel configurations may reveal internal network topology

### Mitigation Strategies

- Regular security audits of the codebase
- Input validation and sanitization
- Minimal required permissions
- Comprehensive logging for audit trails
- User education about secure practices

## Responsible Disclosure

We believe in coordinated disclosure and will work with security researchers to:
- Understand the scope and impact of reported issues
- Develop and test fixes
- Coordinate public disclosure timing
- Provide credit to researchers (if desired)

## Security Updates

Security updates will be:
- Released as soon as possible after validation
- Documented in security advisories
- Announced through appropriate channels
- Backported to supported versions when possible

Thank you for helping keep PuTTY-Manager secure!