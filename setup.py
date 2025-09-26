#!/usr/bin/env python3
"""
Mayondo Wood & Furniture Management System Setup Script
======================================================

This script automates the setup process for the MWF management system.
Run this script on a new machine to get everything up and running.

Usage:
    python setup.py

Requirements:
    - Python 3.8 or higher
    - pip (Python package installer)
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

# Color codes for terminal output
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'

def print_header():
    """Print the setup header"""
    print(f"{Colors.BLUE}{Colors.BOLD}")
    print("=" * 60)
    print("  Mayondo Wood & Furniture Management System")
    print("  Automated Setup Script")
    print("=" * 60)
    print(f"{Colors.END}")

def print_step(step_num, description):
    """Print a setup step"""
    print(f"\n{Colors.YELLOW}{Colors.BOLD}Step {step_num}: {description}{Colors.END}")
    print("-" * 50)

def print_success(message):
    """Print success message"""
    print(f"{Colors.GREEN}✓ {message}{Colors.END}")

def print_error(message):
    """Print error message"""
    print(f"{Colors.RED}✗ {message}{Colors.END}")

def print_info(message):
    """Print info message"""
    print(f"{Colors.BLUE}ℹ {message}{Colors.END}")

def check_python_version():
    """Check if Python version is compatible"""
    print_step(1, "Checking Python Version")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print_error(f"Python 3.8+ required. Current version: {version.major}.{version.minor}")
        print_info("Please install Python 3.8 or higher from https://python.org")
        return False
    
    print_success(f"Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def check_pip():
    """Check if pip is available"""
    print_step(2, "Checking pip")
    
    try:
        import pip
        print_success("pip is available")
        return True
    except ImportError:
        print_error("pip is not installed")
        print_info("Please install pip: https://pip.pypa.io/en/stable/installation/")
        return False

def create_virtual_environment():
    """Create virtual environment"""
    print_step(3, "Creating Virtual Environment")
    
    venv_path = Path("venv")
    
    if venv_path.exists():
        print_info("Virtual environment already exists")
        return True
    
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print_success("Virtual environment created successfully")
        return True
    except subprocess.CalledProcessError:
        print_error("Failed to create virtual environment")
        return False

def get_activate_script():
    """Get the correct activation script path"""
    if platform.system() == "Windows":
        return "venv\\Scripts\\activate"
    else:
        return "venv/bin/activate"

def install_requirements():
    """Install Python requirements"""
    print_step(4, "Installing Python Requirements")
    
    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print_error("requirements.txt not found")
        return False
    
    activate_script = get_activate_script()
    
    if platform.system() == "Windows":
        pip_cmd = f"{activate_script} && pip install -r requirements.txt"
    else:
        pip_cmd = f"source {activate_script} && pip install -r requirements.txt"
    
    try:
        subprocess.run(pip_cmd, shell=True, check=True)
        print_success("Requirements installed successfully")
        return True
    except subprocess.CalledProcessError:
        print_error("Failed to install requirements")
        return False

def run_migrations():
    """Run Django migrations"""
    print_step(5, "Running Database Migrations")
    
    activate_script = get_activate_script()
    
    if platform.system() == "Windows":
        migrate_cmd = f"{activate_script} && python manage.py migrate"
    else:
        migrate_cmd = f"source {activate_script} && python manage.py migrate"
    
    try:
        subprocess.run(migrate_cmd, shell=True, check=True)
        print_success("Database migrations completed")
        return True
    except subprocess.CalledProcessError:
        print_error("Failed to run migrations")
        return False

def create_superuser():
    """Create Django superuser"""
    print_step(6, "Creating Admin User")
    
    print_info("You'll need to create an admin user manually.")
    print_info("Run the following command after setup:")
    print(f"{Colors.YELLOW}source {get_activate_script()} && python manage.py createsuperuser{Colors.END}")
    
    return True

def collect_static_files():
    """Collect static files"""
    print_step(7, "Collecting Static Files")
    
    activate_script = get_activate_script()
    
    if platform.system() == "Windows":
        collect_cmd = f"{activate_script} && python manage.py collectstatic --noinput"
    else:
        collect_cmd = f"source {activate_script} && python manage.py collectstatic --noinput"
    
    try:
        subprocess.run(collect_cmd, shell=True, check=True)
        print_success("Static files collected")
        return True
    except subprocess.CalledProcessError:
        print_error("Failed to collect static files")
        return False

def create_startup_script():
    """Create startup script"""
    print_step(8, "Creating Startup Scripts")
    
    # Create Linux/Mac startup script
    startup_script = """#!/bin/bash
# Mayondo Wood & Furniture Management System Startup Script

echo "Starting Mayondo Wood & Furniture Management System..."
echo "=================================================="

# Activate virtual environment
source venv/bin/activate

# Run the development server
python manage.py runserver 0.0.0.0:8000
"""
    
    with open("start_server.sh", "w") as f:
        f.write(startup_script)
    
    # Make it executable
    os.chmod("start_server.sh", 0o755)
    
    # Create Windows startup script
    windows_script = """@echo off
echo Starting Mayondo Wood & Furniture Management System...
echo ==================================================

REM Activate virtual environment
call venv\\Scripts\\activate

REM Run the development server
python manage.py runserver 0.0.0.0:8000
"""
    
    with open("start_server.bat", "w") as f:
        f.write(windows_script)
    
    print_success("Startup scripts created")
    return True

def print_completion_message():
    """Print setup completion message"""
    print(f"\n{Colors.GREEN}{Colors.BOLD}")
    print("=" * 60)
    print("  SETUP COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print(f"{Colors.END}")
    
    print(f"\n{Colors.BLUE}Next Steps:{Colors.END}")
    print("1. Create an admin user:")
    print(f"   {Colors.YELLOW}source {get_activate_script()} && python manage.py createsuperuser{Colors.END}")
    
    print("\n2. Start the development server:")
    if platform.system() == "Windows":
        print(f"   {Colors.YELLOW}start_server.bat{Colors.END}")
    else:
        print(f"   {Colors.YELLOW}./start_server.sh{Colors.END}")
    print("   OR")
    print(f"   {Colors.YELLOW}source {get_activate_script()} && python manage.py runserver 0.0.0.0:8000{Colors.END}")
    
    print("\n3. Open your browser and go to:")
    print(f"   {Colors.YELLOW}http://localhost:8000{Colors.END}")
    
    print(f"\n{Colors.BLUE}Default Login Credentials:{Colors.END}")
    print("   Username: admin")
    print("   Password: (the one you set during superuser creation)")
    
    print(f"\n{Colors.BLUE}System Features:{Colors.END}")
    print("   • Dashboard with business overview")
    print("   • Product management")
    print("   • Customer management")
    print("   • Sales order management")
    print("   • Purchase management")
    print("   • Employee management")
    print("   • Expense tracking")
    print("   • Financial reports")
    
    print(f"\n{Colors.GREEN}Enjoy using the Mayondo Wood & Furniture Management System!{Colors.END}")

def main():
    """Main setup function"""
    print_header()
    
    # Check prerequisites
    if not check_python_version():
        sys.exit(1)
    
    if not check_pip():
        sys.exit(1)
    
    # Setup steps
    steps = [
        create_virtual_environment,
        install_requirements,
        run_migrations,
        create_superuser,
        collect_static_files,
        create_startup_script,
    ]
    
    failed_steps = []
    
    for step in steps:
        if not step():
            failed_steps.append(step.__name__)
    
    if failed_steps:
        print(f"\n{Colors.RED}Setup failed at the following steps:{Colors.END}")
        for step in failed_steps:
            print(f"  • {step}")
        print(f"\n{Colors.YELLOW}Please fix the issues and run the script again.{Colors.END}")
        sys.exit(1)
    
    print_completion_message()

if __name__ == "__main__":
    main()
