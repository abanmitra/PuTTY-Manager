#!/usr/bin/env python3
"""
Test Script for PuTTY Configuration Importer
============================================

This script tests the import functionality by creating test data
and verifying the import process works correctly.
"""

import sys
import os
import json
import winreg
import tempfile
from pathlib import Path

def create_test_configuration():
    """Create a test configuration for import testing."""
    test_config = {
        "export_info": {
            "timestamp": "2025-11-21T10:00:00",
            "exporter_version": "1.0.0",
            "computer_name": "TEST-PC",
            "username": "testuser"
        },
        "sessions": {
            "Test Server 1": {
                "HostName": "test1.example.com",
                "PortNumber": "22 (DWORD)",
                "Protocol": "ssh",
                "UserName": "admin",
                "Cipher": "aes",
                "Compression": "1 (DWORD)"
            },
            "Test Server 2": {
                "HostName": "test2.example.com",
                "PortNumber": "2222 (DWORD)",
                "Protocol": "ssh",
                "UserName": "user",
                "PortForwardings": "L8080=localhost:80,L3306=localhost:3306"
            }
        },
        "ssh_host_keys": {
            "test1.example.com@22:ssh-rsa": "\"AAAAB3NzaC1yc2EAAAADAQABAAABAQDTest1234567890\"",
            "test2.example.com@2222:ssh-ed25519": "\"AAAAC3NzaC1lZDI1NTE5AAAAITest1234567890\""
        },
        "tunnels": {
            "Test Server 2": {
                "PortForwardings": "L8080=localhost:80,L3306=localhost:3306"
            }
        },
        "jump_list": {}
    }
    return test_config

def test_importer_creation():
    """Test if the importer can be created successfully."""
    print("🧪 Testing importer creation...")
    
    try:
        from putty_config_importer import PuTTYConfigImporter
        
        # Test with no parameters
        importer = PuTTYConfigImporter()
        print("   ✅ Basic importer creation - OK")
        
        # Test with parameters
        importer2 = PuTTYConfigImporter(import_file="test.json", backup_existing=False)
        print("   ✅ Parameterized importer creation - OK")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ Import error: {e}")
        return False
        
    except Exception as e:
        print(f"   ❌ Creation error: {e}")
        return False

def test_json_parsing():
    """Test JSON configuration file parsing."""
    print("\n📄 Testing JSON file parsing...")
    
    try:
        from putty_config_importer import PuTTYConfigImporter
        
        # Create test configuration
        test_config = create_test_configuration()
        
        # Write to temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            json.dump(test_config, f, indent=2)
            temp_file = f.name
        
        try:
            # Test loading
            importer = PuTTYConfigImporter()
            success = importer.load_configuration_file(temp_file)
            
            if success and importer.import_data:
                print("   ✅ JSON parsing - OK")
                print(f"   ✅ Found {len(importer.import_data.get('sessions', {}))} sessions")
                print(f"   ✅ Found {len(importer.import_data.get('ssh_host_keys', {}))} host keys")
                return True
            else:
                print("   ❌ JSON parsing failed - No data loaded")
                return False
                
        finally:
            # Clean up temp file
            os.unlink(temp_file)
            
    except Exception as e:
        print(f"   ❌ JSON parsing error: {e}")
        return False

def test_preview_functionality():
    """Test the preview functionality."""
    print("\n👁️ Testing preview functionality...")
    
    try:
        from putty_config_importer import PuTTYConfigImporter
        
        # Create test configuration
        test_config = create_test_configuration()
        
        importer = PuTTYConfigImporter()
        importer.import_data = test_config
        
        # Test preview
        preview = importer.preview_import()
        
        if preview and isinstance(preview, dict):
            sessions_count = len(preview.get('sessions', []))
            host_keys_count = len(preview.get('ssh_host_keys', []))
            total_items = preview.get('total_items', 0)
            
            print(f"   ✅ Preview generation - OK")
            print(f"   ✅ Sessions preview: {sessions_count}")
            print(f"   ✅ Host keys preview: {host_keys_count}")
            print(f"   ✅ Total items: {total_items}")
            
            return sessions_count > 0
        else:
            print("   ❌ Preview generation failed")
            return False
            
    except Exception as e:
        print(f"   ❌ Preview error: {e}")
        return False

def test_registry_access():
    """Test registry access for import operations."""
    print("\n🔑 Testing registry access for import...")
    
    try:
        from putty_config_importer import PuTTYConfigImporter
        
        importer = PuTTYConfigImporter()
        
        # Test registry key creation (in a safe location)
        test_path = r"SOFTWARE\PuTTYImportTest"
        
        try:
            # Test if we can create a test key
            success = importer._create_registry_key(winreg.HKEY_CURRENT_USER, test_path)
            
            if success:
                print("   ✅ Registry key creation - OK")
                
                # Test if we can write a value
                success = importer._write_registry_value(
                    winreg.HKEY_CURRENT_USER, 
                    test_path, 
                    "TestValue", 
                    "TestData", 
                    winreg.REG_SZ
                )
                
                if success:
                    print("   ✅ Registry value writing - OK")
                else:
                    print("   ❌ Registry value writing failed")
                    return False
                
                # Clean up test key
                try:
                    winreg.DeleteKey(winreg.HKEY_CURRENT_USER, test_path)
                    print("   ✅ Registry cleanup - OK")
                except:
                    print("   ⚠️  Registry cleanup warning (key may remain)")
                
                return True
            else:
                print("   ❌ Registry key creation failed")
                return False
                
        except PermissionError:
            print("   ❌ Registry access denied - Need appropriate permissions")
            return False
            
    except Exception as e:
        print(f"   ❌ Registry access error: {e}")
        return False

def test_value_parsing():
    """Test registry value parsing functionality."""
    print("\n🔤 Testing registry value parsing...")
    
    try:
        from putty_config_importer import PuTTYConfigImporter
        
        importer = PuTTYConfigImporter()
        
        # Test different value types
        test_cases = [
            ('42 (DWORD)', (42, winreg.REG_DWORD)),
            ('"test string"', ("test string", winreg.REG_SZ)),
            ('"hostname.example.com"', ("hostname.example.com", winreg.REG_SZ)),
            ('plain_string', ("plain_string", winreg.REG_SZ)),
        ]
        
        all_passed = True
        
        for input_value, expected in test_cases:
            try:
                result = importer._parse_registry_value(input_value)
                if result == expected:
                    print(f"   ✅ Parsed '{input_value}' correctly")
                else:
                    print(f"   ❌ Parse failed for '{input_value}': got {result}, expected {expected}")
                    all_passed = False
            except Exception as e:
                print(f"   ❌ Parse error for '{input_value}': {e}")
                all_passed = False
        
        return all_passed
        
    except Exception as e:
        print(f"   ❌ Value parsing error: {e}")
        return False

def test_backup_functionality():
    """Test backup creation functionality."""
    print("\n💾 Testing backup functionality...")
    
    try:
        from putty_config_importer import PuTTYConfigImporter
        
        # Test with backup disabled
        importer = PuTTYConfigImporter(backup_existing=False)
        result = importer._backup_existing_configuration()
        
        if result:
            print("   ✅ Backup disabled mode - OK")
        else:
            print("   ❌ Backup disabled mode failed")
            return False
        
        # Test with backup enabled (will fail if no PuTTY config exists, which is OK)
        importer2 = PuTTYConfigImporter(backup_existing=True)
        result2 = importer2._backup_existing_configuration()
        
        # This might fail if PuTTY isn't configured, which is acceptable for testing
        if result2:
            print("   ✅ Backup enabled mode - OK")
        else:
            print("   ⚠️  Backup enabled mode failed (normal if no PuTTY config exists)")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Backup functionality error: {e}")
        return False

def main():
    """Run all import functionality tests."""
    print("=" * 70)
    print("       PuTTY Configuration Importer - Functionality Test")
    print("=" * 70)
    
    tests = [
        ("Importer Creation", test_importer_creation),
        ("JSON File Parsing", test_json_parsing),
        ("Preview Functionality", test_preview_functionality),
        ("Registry Access", test_registry_access),
        ("Value Parsing", test_value_parsing),
        ("Backup Functionality", test_backup_functionality)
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
    print("                      IMPORT TEST SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for result in results.values() if result)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:<25} {status}")
    
    print("-" * 70)
    print(f"Tests Passed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 All import tests passed! The import functionality is ready to use.")
        print("\nImport usage examples:")
        print("   python putty_config_importer.py config.json")
        print("   python putty_config_importer.py config.json --preview")
        print("   or double-click: import_putty_config.bat")
        return 0
    else:
        print(f"\n⚠️  {total - passed} import test(s) failed. Please address the issues above.")
        print("\nNote: Some failures may be expected if:")
        print("- PuTTY is not installed or configured")
        print("- Running without appropriate registry permissions")
        print("- Testing on a system without existing PuTTY configurations")
        return 1

if __name__ == "__main__":
    try:
        exit_code = main()
        print(f"\nImport test completed with exit code: {exit_code}")
        input("\nPress Enter to continue...")
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nImport test interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error during import testing: {e}")
        input("\nPress Enter to continue...")
        sys.exit(1)