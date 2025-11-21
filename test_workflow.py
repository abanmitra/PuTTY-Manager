#!/usr/bin/env python3
"""
Complete Export-Import Workflow Test
====================================

This script demonstrates a complete export-import workflow
by creating sample registry entries, exporting them, and then importing them.
"""

import sys
import os
import json
import winreg
import tempfile
from pathlib import Path

def create_sample_putty_config():
    """Create sample PuTTY configuration in registry for testing."""
    print("🔧 Creating sample PuTTY configuration for testing...")
    
    base_path = r"SOFTWARE\PuTTYTest"
    
    try:
        # Create main PuTTY key
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, base_path) as main_key:
            pass
        
        # Create Sessions
        sessions_path = f"{base_path}\\Sessions"
        winreg.CreateKey(winreg.HKEY_CURRENT_USER, sessions_path)
        
        # Create test sessions
        test_sessions = {
            "Demo%20Server%201": {
                "HostName": "demo1.example.com",
                "PortNumber": 22,
                "Protocol": "ssh",
                "UserName": "demo",
                "Cipher": "aes"
            },
            "Demo%20Server%202": {
                "HostName": "demo2.example.com", 
                "PortNumber": 2222,
                "Protocol": "ssh",
                "UserName": "admin",
                "PortForwardings": "L8080=localhost:80"
            }
        }
        
        for session_name, config in test_sessions.items():
            session_path = f"{sessions_path}\\{session_name}"
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, session_path) as session_key:
                for key, value in config.items():
                    if isinstance(value, int):
                        winreg.SetValueEx(session_key, key, 0, winreg.REG_DWORD, value)
                    else:
                        winreg.SetValueEx(session_key, key, 0, winreg.REG_SZ, value)
        
        # Create SSH Host Keys
        hostkeys_path = f"{base_path}\\SshHostKeys"
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, hostkeys_path) as hk_key:
            winreg.SetValueEx(hk_key, "demo1.example.com@22:ssh-rsa", 0, winreg.REG_SZ, 
                            "AAAAB3NzaC1yc2EAAAADAQABAAABgQDTestKey123")
            winreg.SetValueEx(hk_key, "demo2.example.com@2222:ssh-ed25519", 0, winreg.REG_SZ,
                            "AAAAC3NzaC1lZDI1NTE5AAAAIAnotherTestKey456")
        
        print("   ✅ Sample configuration created successfully")
        return base_path
        
    except Exception as e:
        print(f"   ❌ Failed to create sample configuration: {e}")
        return None

def test_export_process(registry_path):
    """Test the export process with the sample configuration."""
    print("\n📤 Testing export process...")
    
    try:
        # Import and modify the exporter to use test registry path
        from putty_config_exporter import PuTTYConfigExporter
        
        # Create temporary exporter with test registry path
        exporter = PuTTYConfigExporter()
        exporter.putty_registry_path = registry_path
        
        # Run export
        config_data = exporter.export_all_configurations()
        
        if config_data and config_data.get('sessions'):
            sessions_count = len(config_data['sessions'])
            host_keys_count = len(config_data.get('ssh_host_keys', {}))
            
            print(f"   ✅ Export successful: {sessions_count} sessions, {host_keys_count} host keys")
            
            # Save to JSON file for import testing
            test_export_file = "test_export_config.json"
            with open(test_export_file, 'w', encoding='utf-8') as f:
                json.dump(config_data, f, indent=2, ensure_ascii=False)
            
            print(f"   ✅ Export saved to: {test_export_file}")
            return test_export_file
        else:
            print("   ❌ Export failed - No data exported")
            return None
            
    except Exception as e:
        print(f"   ❌ Export process error: {e}")
        return None

def test_import_process(export_file, target_registry_path):
    """Test the import process with the exported configuration."""
    print("\n📥 Testing import process...")
    
    try:
        from putty_config_importer import PuTTYConfigImporter
        
        # Create importer
        importer = PuTTYConfigImporter(import_file=export_file, backup_existing=False)
        
        # Modify to use test registry path
        importer.putty_registry_path = target_registry_path
        
        # Load configuration
        if not importer.load_configuration_file(export_file):
            print("   ❌ Failed to load export file")
            return False
        
        # Preview import
        preview = importer.preview_import()
        print(f"   ✅ Preview: {len(preview['sessions'])} sessions to import")
        
        # Run import
        success = importer.run_import(overwrite_existing=True)
        
        if success:
            print(f"   ✅ Import successful")
            print(f"   ✅ Imported {importer.stats['sessions_imported']} sessions")
            print(f"   ✅ Imported {importer.stats['host_keys_imported']} host keys")
            return True
        else:
            print("   ❌ Import failed")
            return False
            
    except Exception as e:
        print(f"   ❌ Import process error: {e}")
        return False

def verify_import_results(target_registry_path):
    """Verify that the import was successful by reading from target registry."""
    print("\n🔍 Verifying import results...")
    
    try:
        sessions_path = f"{target_registry_path}\\Sessions"
        
        # Check if sessions were imported
        imported_sessions = []
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, sessions_path) as sessions_key:
                i = 0
                while True:
                    try:
                        session_name = winreg.EnumKey(sessions_key, i)
                        imported_sessions.append(session_name)
                        i += 1
                    except OSError:
                        break
        except FileNotFoundError:
            print("   ❌ No imported sessions found")
            return False
        
        if imported_sessions:
            print(f"   ✅ Found {len(imported_sessions)} imported sessions:")
            for session in imported_sessions:
                print(f"      - {session}")
            
            # Check SSH host keys
            hostkeys_path = f"{target_registry_path}\\SshHostKeys"
            imported_keys = []
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, hostkeys_path) as hk_key:
                    i = 0
                    while True:
                        try:
                            key_name, _, _ = winreg.EnumValue(hk_key, i)
                            imported_keys.append(key_name)
                            i += 1
                        except OSError:
                            break
            except FileNotFoundError:
                pass
            
            if imported_keys:
                print(f"   ✅ Found {len(imported_keys)} imported host keys")
            
            return True
        else:
            print("   ❌ No sessions found after import")
            return False
            
    except Exception as e:
        print(f"   ❌ Verification error: {e}")
        return False

def cleanup_test_data(registry_paths, files_to_delete):
    """Clean up test data from registry and filesystem."""
    print("\n🧹 Cleaning up test data...")
    
    # Clean up registry keys
    for registry_path in registry_paths:
        try:
            # Delete all subkeys first
            def delete_key_recursive(hkey, key_path):
                try:
                    with winreg.OpenKey(hkey, key_path) as key:
                        # Get all subkeys
                        subkeys = []
                        i = 0
                        while True:
                            try:
                                subkey_name = winreg.EnumKey(key, i)
                                subkeys.append(subkey_name)
                                i += 1
                            except OSError:
                                break
                        
                        # Delete subkeys recursively
                        for subkey in subkeys:
                            delete_key_recursive(hkey, f"{key_path}\\{subkey}")
                    
                    # Delete the key itself
                    winreg.DeleteKey(hkey, key_path)
                except FileNotFoundError:
                    pass
            
            delete_key_recursive(winreg.HKEY_CURRENT_USER, registry_path)
            print(f"   ✅ Cleaned up registry: {registry_path}")
            
        except Exception as e:
            print(f"   ⚠️  Registry cleanup warning for {registry_path}: {e}")
    
    # Clean up files
    for file_path in files_to_delete:
        try:
            if os.path.exists(file_path):
                os.unlink(file_path)
                print(f"   ✅ Deleted file: {file_path}")
        except Exception as e:
            print(f"   ⚠️  File cleanup warning for {file_path}: {e}")

def main():
    """Run the complete export-import workflow test."""
    print("=" * 70)
    print("              Complete Export-Import Workflow Test")
    print("=" * 70)
    
    source_registry_path = None
    target_registry_path = None
    files_to_cleanup = []
    
    try:
        # Step 1: Create sample configuration
        source_registry_path = create_sample_putty_config()
        if not source_registry_path:
            return 1
        
        # Step 2: Test export
        export_file = test_export_process(source_registry_path)
        if not export_file:
            return 1
        files_to_cleanup.append(export_file)
        
        # Step 3: Test import to different location
        target_registry_path = f"{source_registry_path}Import"
        if not test_import_process(export_file, target_registry_path):
            return 1
        
        # Step 4: Verify import results
        if not verify_import_results(target_registry_path):
            return 1
        
        print("\n" + "=" * 70)
        print("                    WORKFLOW TEST SUMMARY")
        print("=" * 70)
        print("✅ Sample configuration creation - PASSED")
        print("✅ Configuration export process - PASSED")
        print("✅ Configuration import process - PASSED")
        print("✅ Import result verification - PASSED")
        print("-" * 70)
        print("🎉 Complete export-import workflow test PASSED!")
        print("\nThe PuTTY Configuration Export/Import system is fully functional!")
        
        return 0
        
    except Exception as e:
        print(f"\n❌ Workflow test failed: {e}")
        return 1
        
    finally:
        # Cleanup
        registry_paths = [p for p in [source_registry_path, target_registry_path] if p]
        if registry_paths or files_to_cleanup:
            cleanup_test_data(registry_paths, files_to_cleanup)

if __name__ == "__main__":
    try:
        exit_code = main()
        print(f"\nWorkflow test completed with exit code: {exit_code}")
        input("\nPress Enter to continue...")
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nWorkflow test interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\nUnexpected error during workflow test: {e}")
        input("\nPress Enter to continue...")
        sys.exit(1)