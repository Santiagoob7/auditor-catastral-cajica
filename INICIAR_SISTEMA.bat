@echo off
setlocal enabledelayedexpansion
title AUDITOR CATASTRAL INTELIGENTE DE CAJICA - UNIVERSIDAD DE LA SABANA

echo ===============================================================================
echo        AUDITOR CATASTRAL INTELIGENTE DE CAJICA - CUNDINAMARCA
echo        Sistema Pericial Forense con Inteligencia Artificial
echo        Facultad de Ingenieria - Universidad de La Sabana
echo ===============================================================================
echo.

:: 1. Comprobar si Python esta instalado en el sistema
echo [1/3] Verificando entorno de Python...
where python >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo [ERROR] No se encontro Python en el sistema.
    echo Por favor instale Python 3.10 o superior asegurandose de marcar:
    echo "Add python.exe to PATH"
    echo Descarga oficial: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo       Detectado: !PYTHON_VERSION!
echo.

:: 2. Comprobar e instalar dependencias automaticamente
echo [2/3] Verificando librerias y dependencias del sistema...
python -c "import streamlit, folium, plotly, reportlab, fpdf, xgboost, torch, shapely, geopandas" >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo       Se detectaron dependencias pendientes por instalar.
    echo       Instalando paquetes automaticamente desde requirements.txt...
    echo       (Esto solo tomara un par de minutos la primera vez)
    echo.
    python -m pip install -r requirements.txt
    if %ERRORLEVEL% neq 0 (
        echo [ERROR] Ocurrio un fallo durante la instalacion de dependencias.
        echo Puede intentar ejecutar manualmente en consola: pip install -r requirements.txt
        echo.
        pause
        exit /b 1
    )
    echo       Dependencias instaladas y validadas con exito.
) else (
    echo       Todas las dependencias ya estan instaladas y listas.
)
echo.

:: 3. Iniciar el servidor local de Streamlit y abrir navegador
echo [3/3] Iniciando el Auditor Catastral de Cajica en http://localhost:8501...
echo.
echo ===============================================================================
echo   La aplicacion se abrira automaticamente en su navegador web.
echo   Para detener el programa, presione Ctrl + C en esta consola.
echo ===============================================================================
echo.

start "" "http://localhost:8501"
python -m streamlit run app/main.py --server.port=8501 --server.headless=true

pause
