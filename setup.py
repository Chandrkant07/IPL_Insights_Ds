#!/usr/bin/env python3
"""
Setup script for IPL Performance Analytics & Predictive Insights
This script helps users set up the environment and verify installation
"""

import subprocess
import sys
import os
import pandas as pd

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    else:
        print(f"✅ Python version {version.major}.{version.minor}.{version.micro} is compatible")
        return True

def install_requirements():
    """Install required packages"""
    try:
        print("📦 Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False
    except FileNotFoundError:
        print("❌ requirements.txt not found")
        return False

def verify_data_file():
    """Verify that the data file exists and is readable"""
    if not os.path.exists("Cricket_data.csv"):
        print("❌ Cricket_data.csv not found in current directory")
        return False
    
    try:
        df = pd.read_csv("Cricket_data.csv")
        print(f"✅ Data file loaded successfully: {len(df)} records")
        print(f"   Columns: {len(df.columns)}")
        print(f"   Sample columns: {list(df.columns[:5])}")
        return True
    except Exception as e:
        print(f"❌ Error reading data file: {e}")
        return False

def test_imports():
    """Test if all required packages can be imported"""
    required_packages = [
        "streamlit",
        "pandas", 
        "numpy",
        "plotly",
        "seaborn",
        "matplotlib",
        "sklearn"
    ]
    
    failed_imports = []
    
    for package in required_packages:
        try:
            if package == "sklearn":
                import sklearn
            else:
                __import__(package)
            print(f"✅ {package} imported successfully")
        except ImportError:
            print(f"❌ Failed to import {package}")
            failed_imports.append(package)
    
    return len(failed_imports) == 0

def main():
    """Main setup function"""
    print("🏏 IPL Performance Analytics Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("⚠️  Package installation failed. Please install manually:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    
    # Test imports
    print("\n🔍 Testing package imports...")
    if not test_imports():
        print("❌ Some packages failed to import. Please check installation.")
        sys.exit(1)
    
    # Verify data file
    print("\n📊 Verifying data file...")
    if not verify_data_file():
        print("❌ Data file verification failed.")
        sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\n🚀 To run the application:")
    print("   streamlit run app.py")
    print("\n📖 For a quick demo:")
    print("   streamlit run demo.py")
    print("\n📚 Read README.md for detailed documentation")

if __name__ == "__main__":
    main()

