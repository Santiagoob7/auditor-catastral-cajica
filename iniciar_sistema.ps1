# ===============================================================================
# AUDITOR CATASTRAL INTELIGENTE DE CAJICÁ - UNIVERSIDAD DE LA SABANA
# Script de inicio rápido en PowerShell con autoinstalación de dependencias
# ===============================================================================

Write-Host "===============================================================================" -ForegroundColor Cyan
Write-Host "       AUDITOR CATASTRAL INTELIGENTE DE CAJICA - CUNDINAMARCA" -ForegroundColor White
Write-Host "       Sistema Pericial Forense con Inteligencia Artificial" -ForegroundColor Yellow
Write-Host "       Facultad de Ingenieria - Universidad de La Sabana" -ForegroundColor Gray
Write-Host "===============================================================================" -ForegroundColor Cyan
Write-Host ""

# 1. Verificar Python
Write-Host "[1/3] Verificando entorno de Python..." -ForegroundColor Cyan
try {
    $pyVer = & python --version 2>&1
    Write-Host "      Detectado: $pyVer" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] No se encontro Python en el sistema." -ForegroundColor Red
    Write-Host "Por favor instale Python 3.10+ desde https://www.python.org/downloads/ marcando 'Add python.exe to PATH'." -ForegroundColor Yellow
    pause
    exit 1
}

# 2. Verificar e instalar dependencias
Write-Host "[2/3] Verificando librerias y dependencias del sistema..." -ForegroundColor Cyan
$check = & python -c "import streamlit, folium, plotly, reportlab, fpdf, xgboost, torch, shapely, geopandas" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "      Faltan dependencias. Instalando automaticamente desde requirements.txt..." -ForegroundColor Yellow
    & python -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[ERROR] Fallo la instalacion de dependencias." -ForegroundColor Red
        pause
        exit 1
    }
    Write-Host "      Dependencias instaladas exitosamente." -ForegroundColor Green
} else {
    Write-Host "      Todas las dependencias ya estan instaladas y listas." -ForegroundColor Green
}

# 3. Iniciar Streamlit y abrir navegador
Write-Host "[3/3] Iniciando el Auditor Catastral de Cajica en http://localhost:8501..." -ForegroundColor Cyan
Write-Host ""
Write-Host "La aplicacion se abrira en su navegador predeterminado." -ForegroundColor White
Write-Host "Para detener el servidor, presione Ctrl + C en esta consola." -ForegroundColor Gray
Write-Host ""

Start-Process "http://localhost:8501"
& python -m streamlit run app/main.py --server.port=8501 --server.headless=true
