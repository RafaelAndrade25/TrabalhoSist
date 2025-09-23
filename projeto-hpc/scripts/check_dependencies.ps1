# scripts/check_dependencies.ps1
Write-Host "=== Checking Dependencies ===" -ForegroundColor Green

# Testar Python
Write-Host "1. Testing Python..." -ForegroundColor Yellow
python --version
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Python OK" -ForegroundColor Green
} else {
    Write-Host "✗ Python NOT FOUND" -ForegroundColor Red
}

# Testar importação de módulos (COM ASPAS CORRETAS)
Write-Host "2. Testing Python modules..." -ForegroundColor Yellow
python -c "import pydicom, numpy, mpi4py, matplotlib, PIL; print('✓ All modules imported successfully')"
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ All dependencies OK" -ForegroundColor Green
} else {
    Write-Host "✗ Some dependencies missing" -ForegroundColor Red
}

Write-Host "Dependency check completed" -ForegroundColor Green