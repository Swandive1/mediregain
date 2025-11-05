#!/usr/bin/env python3
"""
Setup script for Mediplast Admin Backend
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("Error: Python 3.7 or higher is required")
        sys.exit(1)
    print(f"✓ Python {sys.version.split()[0]} detected")

def install_requirements():
    """Install required packages"""
    print("Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Requirements installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"Error installing requirements: {e}")
        sys.exit(1)

def check_database():
    """Check if database file exists"""
    db_path = "../scraping/mediplast_final.db"
    if os.path.exists(db_path):
        print(f"✓ Database found at {db_path}")
    else:
        print(f"Warning: Database not found at {db_path}")
        print("Please ensure the database file exists before running the application")

def create_directories():
    """Create necessary directories"""
    dirs = [
        "app/static/css",
        "app/static/js", 
        "app/static/img",
        "app/templates",
        "app/models",
        "app/routes"
    ]
    
    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)
    print("✓ Directory structure created")

def main():
    """Main setup function"""
    print("Setting up Mediplast Admin Backend...")
    print("=" * 40)
    
    check_python_version()
    create_directories()
    install_requirements()
    check_database()
    
    print("=" * 40)
    print("Setup complete!")
    print("\nTo run the application:")
    print("  python run.py")
    print("\nThen open your browser to:")
    print("  http://localhost:5000")

if __name__ == "__main__":
    main()
