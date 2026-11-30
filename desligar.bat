@echo off
setlocal

where gh >nul 2>nul
if errorlevel 1 (
    echo GitHub CLI ^(gh^) nao encontrado. Instale-o e rode: gh auth login
    exit /b 1
)

gh variable set PROSPECTOR_ENABLED --body false --repo pegorarogabriel/prospector-agente
if errorlevel 1 (
    echo Nao foi possivel desligar o Prospector. Confira o acesso com: gh auth status
    exit /b 1
)

gh variable get PROSPECTOR_ENABLED --repo pegorarogabriel/prospector-agente >nul
if errorlevel 1 (
    echo O GitHub nao confirmou a variavel PROSPECTOR_ENABLED.
    exit /b 1
)

echo Prospector PAUSADO. PROSPECTOR_ENABLED=false.
echo Os agendamentos continuam cadastrados, mas seus jobs serao pulados.
