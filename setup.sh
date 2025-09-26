#!/bin/bash

echo "========================================"
echo "Mayondo Wood & Furniture Setup Script"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ from https://python.org"
    exit 1
fi

echo "Python found. Starting setup..."
echo

# Run the Python setup script
python3 setup.py

echo
echo "Setup completed!"
