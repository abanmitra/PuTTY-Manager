#!/usr/bin/env python3
"""
Test Script for PuTTY Configuration Exporter
============================================

This script tests the basic functionality of the PuTTY Configuration Exporter
to ensure everything is working correctly before running the main export.
"""

import sys
import os
import winreg
from pathlib import Path

def test_python_version():
    """Test if Python version is compatible."""
    print("🐍 Testing Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor}.{version.micro} - Requires Python 3.7+")
        return False

def test_dependencies():
    """Test if required dependencies are available."""
    print("\n📦 Testing dependencies...")
    
    required_modules = [
        ('winreg', 'Windows Registry access'),
        ('json', 'JSON processing'),
        ('datetime', 'Date/time handling'),
        ('urllib.parse', 'URL parsing'),
        ('logging', 'Logging functionality'),
        ('argparse', 'Command line parsing'),
        ('typing', 'Type annotations')
    ]
    
    optional_modules = [
        ('dotenv', 'Environment variable loading')
    ]
    
    success = True
    
    # Test required modules
    for module_name, description in required_modules:
        try:
            __import__(module_name)
            print(f"   ✅ {module_name:<15} - {description}")
        except ImportError:
            print(f"   ❌ {module_name:<15} - {description} (REQUIRED)")
            success = False
    
    # Test optional modules
    for module_name, description in optional_modules:
        try:
            __import__(module_name)
            print(f"   ✅ {module_name:<15} - {description}")
        except ImportError:
            print(f"   ⚠️  {module_name:<15} - {description} (optional, install with: pip install python-dotenv)")
    
    return success

def test_registry_access():
    """Test if Windows registry can be accessed."""
    print("\n🔑 Testing Windows Registry access...")
    
    try:
        # Try to access the PuTTY registry path
        putty_path = r"SOFTWARE\SimonTatham\PuTTY"
        
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, putty_path) as key:
            print("   ✅ PuTTY registry key found - Configurations detected")
            
            # Test reading some subkeys
            try:
                sessions_key = winreg.OpenKey(key, "Sessions")
                sessions_key.Close()
                print("   ✅ Sessions registry key accessible")
            except FileNotFoundError:
                print("   ⚠️  No saved sessions found (this is normal if you haven't saved any PuTTY sessions)")
            
        return True
        
    except FileNotFoundError:
        print("   ⚠️  PuTTY registry key not found")
        print("      This could mean:")
        print("      - PuTTY is not installed")
        print("      - PuTTY has never been run")
        print("      - Using portable PuTTY (which doesn't use registry)")
        return False
        
    except PermissionError:
        print("   ❌ Registry access denied - Check permissions")
        return False
        
    except Exception as e:
        print(f"   ❌ Registry access error: {e}")
        return False

def test_file_permissions():
    """Test if files can be created in the current directory."""
    print("\n📁 Testing file creation permissions...")
    
    try:
        test_file = "test_permissions.tmp"
        with open(test_file, 'w') as f:
            f.write("test")
        
        os.remove(test_file)
        print("   ✅ File creation permissions - OK")
        return True
        
    except Exception as e:
        print(f"   ❌ File creation failed: {e}")
        return False

def test_main_module():
    """Test if the main exporter module can be imported."""
    print("\n🔧 Testing main exporter module...")
    
    try:
        # Try to import the main module
        import putty_config_exporter
        print("   ✅ Main module imports successfully")
        
        # Try to create an instance
        exporter = putty_config_exporter.PuTTYConfigExporter()
        print("   ✅ Exporter class instantiation - OK")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ Import error: {e}")
        return False
        
    except Exception as e:
        print(f"   ❌ Module test error: {e}")
        return False

def test_environment_config():
    """Test environment configuration loading."""
    print("\n🌍 Testing environment configuration...")
    
    env_file = Path(".env")
    if env_file.exists():
        print("   ✅ .env file found")
        
        try:
            from dotenv import load_dotenv
            load_dotenv()
            print("   ✅ Environment variables loaded")
        except ImportError:
            print("   ⚠️  python-dotenv not installed (optional)")
        except Exception as e:
            print(f"   ⚠️  Environment loading issue: {e}")
    else:
        print("   ⚠️  .env file not found (optional)")
    
    return True

def main():
    """Run all tests."""
    print("=" * 70)
    print("         PuTTY Configuration Exporter - System Test")
    print("=" * 70)
    
    tests = [
        ("Python Version", test_python_version),
        ("Dependencies", test_dependencies),
        ("Registry Access", test_registry_access),
        ("File Permissions", test_file_permissions),
        ("Main Module", test_main_module),
        ("Environment Config", test_environment_config)
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"\n   ❌ Test '{test_name}' failed with error: {e}")
            results[test_name] = False
    
    # Summary
    print("\n" + "=" * 70)
    print("                           TEST SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for result in results.values() if result)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:<25} {status}")
    
    print("-" * 70)
    print(f"Tests Passed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed! The PuTTY Configuration Exporter is ready to use.")
        print("\nTo run the exporter:")
        print("   python putty_config_exporter.py")
        print("   or double-click: export_putty_config.bat")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please address the issues above.")
        print("\nCommon solutions:")
        print("- Install missing dependencies: pip install -r requirements.txt")
        print("- Ensure PuTTY is installed and has been run at least once")
        print("- Check file permissions in the current directory")
        return 1

if __name__ == "__main__":
    try:
        exit_code = main()
        print(f"\nTest completed with exit code: {exit_code}")
        input("\nPress Enter to continue...")
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error during testing: {e}")
        input("\nPress Enter to continue...")
        sys.exit(1)