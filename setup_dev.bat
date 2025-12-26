@echo off
REM Script de setup do ambiente de desenvolvimento

echo ========================================
echo YouTube Downloader - Setup Desenvolvimento
echo ========================================
echo.

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo.
    echo Por favor, instale Python 3.8 ou superior:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANTE: Durante a instalacao, marque "Add Python to PATH"
    pause
    exit /b 1
)

echo [OK] Python encontrado
python --version
echo.

REM Criar ambiente virtual (opcional mas recomendado)
echo Deseja criar ambiente virtual? (Recomendado)
echo Isso mantem as dependencias isoladas.
echo.
set /p CREATE_VENV="Criar ambiente virtual? (s/n): "

if /i "%CREATE_VENV%"=="s" (
    echo.
    echo Criando ambiente virtual...
    python -m venv venv

    if errorlevel 1 (
        echo [ERRO] Falha ao criar ambiente virtual!
        pause
        exit /b 1
    )

    echo [OK] Ambiente virtual criado
    echo.
    echo Ativando ambiente virtual...
    call venv\Scripts\activate.bat

    if errorlevel 1 (
        echo [ERRO] Falha ao ativar ambiente virtual!
        pause
        exit /b 1
    )

    echo [OK] Ambiente virtual ativado
)

echo.
echo Instalando dependencias...
echo.

pip install --upgrade pip
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [ERRO] Falha ao instalar dependencias!
    pause
    exit /b 1
)

echo.
echo ========================================
echo Setup concluido com sucesso!
echo ========================================
echo.
echo Proximos passos:
echo.

if /i "%CREATE_VENV%"=="s" (
    echo 1. Para ativar o ambiente virtual no futuro:
    echo    venv\Scripts\activate
    echo.
)

echo Execute o aplicativo com:
echo    python src/main.py
echo    ou
echo    run.bat
echo.
echo Para compilar:
echo    python build.py
echo.

pause
