@echo off
REM Script para executar o YouTube Downloader em modo desenvolvimento

echo ========================================
echo YouTube Downloader - Modo Desenvolvimento
echo ========================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo Por favor, instale Python 3.8 ou superior.
    pause
    exit /b 1
)

REM Verificar se dependências estão instaladas
echo Verificando dependencias...
pip show yt-dlp >nul 2>&1
if errorlevel 1 (
    echo [AVISO] Dependencias nao encontradas. Instalando...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERRO] Falha ao instalar dependencias!
        pause
        exit /b 1
    )
)

echo.
echo Iniciando aplicacao...
echo.

REM Executar aplicação
python src/main.py

if errorlevel 1 (
    echo.
    echo [ERRO] Aplicacao encerrada com erro!
    pause
)
