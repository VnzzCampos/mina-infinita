@echo off
chcp 65001 >nul
setlocal
set OUT=%~dp0diagnostico.txt
echo ================================================== > "%OUT%"
echo DIAGNOSTICO DO COMPUTADOR - MINA INFINITA >> "%OUT%"
echo Data: %DATE% %TIME% >> "%OUT%"
echo Computador: %COMPUTERNAME% >> "%OUT%"
echo ================================================== >> "%OUT%"
echo. >> "%OUT%"

echo [GIT] >> "%OUT%"
git --version >> "%OUT%" 2>&1
echo. >> "%OUT%"

echo [GITHUB CLI] >> "%OUT%"
gh --version >> "%OUT%" 2>&1
echo. >> "%OUT%"

echo [NODE.JS] >> "%OUT%"
node --version >> "%OUT%" 2>&1
echo. >> "%OUT%"

echo [NPM] >> "%OUT%"
call npm --version >> "%OUT%" 2>&1
echo. >> "%OUT%"

echo [PYTHON] >> "%OUT%"
python --version >> "%OUT%" 2>&1
echo. >> "%OUT%"

echo [ROJO] >> "%OUT%"
rojo --version >> "%OUT%" 2>&1
echo. >> "%OUT%"

echo [BLENDER] >> "%OUT%"
if exist "C:\Program Files\Blender Foundation" (
  dir /b "C:\Program Files\Blender Foundation" >> "%OUT%" 2>&1
) else (
  echo Nao encontrado na pasta padrao >> "%OUT%"
)
echo. >> "%OUT%"

echo [ROBLOX STUDIO] >> "%OUT%"
if exist "%LOCALAPPDATA%\Roblox\Versions" (
  echo Instalado em %LOCALAPPDATA%\Roblox\Versions >> "%OUT%"
) else (
  echo Nao encontrado >> "%OUT%"
)
echo. >> "%OUT%"

echo [ESPACO EM DISCO] >> "%OUT%"
wmic logicaldisk get caption,freespace,size >> "%OUT%" 2>&1
echo. >> "%OUT%"

echo [SISTEMA] >> "%OUT%"
ver >> "%OUT%" 2>&1
echo. >> "%OUT%"

echo.
echo Diagnostico pronto. Resultado salvo em:
echo %OUT%
echo.
echo Abra o arquivo e cole o conteudo no Claude.
echo.
notepad "%OUT%"
endlocal
