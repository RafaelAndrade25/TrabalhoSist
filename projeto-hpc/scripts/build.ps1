# scripts/build.ps1
Write-Host "=== Building HPC Project (Windows) ===" -ForegroundColor Green

# Criar diretório binário
New-Item -ItemType Directory -Force -Path "../bin" | Out-Null

# Verificar se Python está instalado
Write-Host "Checking Python installation..." -ForegroundColor Yellow
$pythonVersion = python --version 2>$null
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Python not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python from https://python.org" -ForegroundColor Red
    exit 1
}
Write-Host "Python found: $pythonVersion" -ForegroundColor Green

# Verificar se pip está funcionando
Write-Host "Checking pip..." -ForegroundColor Yellow
pip --version
if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: pip not working" -ForegroundColor Red
    exit 1
}

# Instalar dependências Python
if (Test-Path "../env/requirements.txt") {
    Write-Host "Installing Python dependencies..." -ForegroundColor Yellow
    pip install -r ../env/requirements.txt

    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to install dependencies" -ForegroundColor Red
        exit 1
    }
} else {
    Write-Host "WARNING: requirements.txt not found" -ForegroundColor Yellow
}

Write-Host "Build completed successfully" -ForegroundColor Green