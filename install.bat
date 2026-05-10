@echo off
REM Script de instalação rápida do Agente Organizador
REM Para Windows

echo 🤖 Instalando Agente Organizador de Arquivos com IA...
echo.

REM Verifica se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python não encontrado. Instale Python 3.8+ primeiro.
    echo    Baixe em: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python encontrado
python --version
echo.

REM Cria ambiente virtual
echo 📦 Criando ambiente virtual...
python -m venv venv

REM Ativa ambiente virtual
echo 🔌 Ativando ambiente virtual...
call venv\Scripts\activate.bat

REM Instala dependências
echo ⬇️  Instalando dependências...
pip install -r requirements.txt --quiet

echo.
echo ✨ Instalação concluída!
echo.
echo 📋 Próximos passos:
echo   1. Configure sua chave da API:
echo      copy .env.example .env
echo      REM Edite o .env e cole sua chave do Anthropic
echo.
echo   2. Coloque arquivos na pasta 'entrada\'
echo.
echo   3. Execute o agente:
echo      venv\Scripts\activate.bat
echo      python agente.py
echo.
pause
