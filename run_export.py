# PuTTY Configuration Exporter - Run Script
# ========================================
# 
# Simple runner script for easy execution
# This script provides a convenient way to run the exporter with common options

import os
import sys
from pathlib import Path

# Add the current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

try:
    from putty_config_exporter import main
    
    if __name__ == "__main__":
        print("🔧 PuTTY Configuration Exporter")
        print("=" * 50)
        print("Starting export process...")
        print()
        
        exit_code = main()
        
        if exit_code == 0:
            print("\n✅ Export completed successfully!")
            input("\nPress Enter to continue...")
        else:
            print("\n❌ Export failed!")
            input("\nPress Enter to continue...")
            
        sys.exit(exit_code)
        
except ImportError as e:
    print(f"❌ Error importing main module: {e}")
    print("\nPlease ensure all dependencies are installed:")
    print("pip install -r requirements.txt")
    input("\nPress Enter to continue...")
    sys.exit(1)
    
except Exception as e:
    print(f"❌ Unexpected error: {e}")
    input("\nPress Enter to continue...")
    sys.exit(1)