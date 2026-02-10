#!/bin/bash

# Finance Management System - Quick Start Script
# This script sets up and runs the application

echo "================================================="
echo "Finance Management System - Quick Start"
echo "================================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed!"
    echo "Please install Python 3.7 or higher from https://python.org"
    exit 1
fi

echo "✓ Python is installed"
python3 --version
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "ERROR: pip3 is not installed!"
    echo "Please install pip3"
    exit 1
fi

echo "✓ pip3 is installed"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo "✓ Dependencies installed successfully"
echo ""

# Create database directory
mkdir -p database
echo "✓ Database directory created"
echo ""

# Run the application
echo "================================================="
echo "Starting Finance Management System..."
echo "================================================="
echo ""
echo "The application will be available at:"
echo "http://127.0.0.1:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""
echo "================================================="
echo ""

python3 app.py