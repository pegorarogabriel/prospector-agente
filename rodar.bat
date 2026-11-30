@echo off
setlocal

where gh >nul 2>nul
if errorlevel 1 (
    echo GitHub CLI ^(gh^) nao encontrado. Instale-o e rode: gh auth login
    exit /b 1
)

gh variable set PROSPECTOR_ENABLED --body true --repo pegorarogabriel/prospector-agente
if errorlevel 1 (
    echo Nao foi possivel ligar o Prospector. Confira o acesso com: gh auth status
    exit /b 1
)

gh variable get PROSPECTOR_ENABLED --repo pegorarogabriel/prospector-agente >nul
if errorlevel 1 (
    echo O GitHub nao confirmou a variavel PROSPECTOR_ENABLED.
    exit /b 1
)

echo Prospector LIGADO. PROSPECTOR_ENABLED=true.
echo A coleta diaria, as respostas e o agente semanal seguirao os horarios do GitHub Actions.
