
# 8. Create installation guide script for PowerShell
install_script = """# Hospital Management System - Installation Script
# Run this in PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Hospital Management System - Installer" -ForegroundColor Cyan
Write-Host "Praktikum 2: SQL dan DML" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "[1/5] Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found. Please install Python 3.8+ first!" -ForegroundColor Red
    Write-Host "Download from: https://www.python.org/downloads/" -ForegroundColor Yellow
    exit 1
}

# Create virtual environment
Write-Host ""
Write-Host "[2/5] Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "Virtual environment already exists, skipping..." -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host ""
Write-Host "[3/5] Activating virtual environment..." -ForegroundColor Yellow
& .\\venv\\Scripts\\Activate.ps1
Write-Host "✓ Virtual environment activated" -ForegroundColor Green

# Install dependencies
Write-Host ""
Write-Host "[4/5] Installing dependencies..." -ForegroundColor Yellow
pip install --upgrade pip
pip install -r requirements.txt
Write-Host "✓ Dependencies installed" -ForegroundColor Green

# Check MySQL connection
Write-Host ""
Write-Host "[5/5] Checking XAMPP/MySQL status..." -ForegroundColor Yellow
Write-Host "Please ensure XAMPP is running with MySQL service started!" -ForegroundColor Yellow
Write-Host ""

# Instructions
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Installation Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Make sure XAMPP is running (MySQL service)" -ForegroundColor White
Write-Host "2. Run: python hospital_db_manager.py" -ForegroundColor White
Write-Host "3. Select menu 1 to setup database" -ForegroundColor White
Write-Host ""
Write-Host "To activate virtual environment later:" -ForegroundColor Yellow
Write-Host "   .\\venv\\Scripts\\Activate.ps1" -ForegroundColor White
Write-Host ""
"""

with open('install.ps1', 'w', encoding='utf-8') as f:
    f.write(install_script)

print("✓ Created: install.ps1")
