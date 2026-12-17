@echo off
chcp 65001 >nul
cd /d "%~dp0.."

set REPOURL=https://github.com/VnzzCampos/mina-infinita.git

echo ==================================================
echo  MINA INFINITA - Enviar o projeto para o GitHub
echo ==================================================
echo.
echo Repositorio: %REPOURL%
echo Pasta local: %CD%
echo.
echo Este script ENVIA os arquivos desta pasta para o GitHub.
echo Ele nao apaga nada do seu computador.
echo.

if not exist ".git" (
  echo ERRO: rode primeiro o 1-INICIAR-GIT.bat
  echo.
  pause
  exit /b 1
)

set /p CONFIRMA=Digite SIM para enviar, ou feche a janela para cancelar: 
if /i not "%CONFIRMA%"=="SIM" (
  echo.
  echo Cancelado. Nada foi enviado.
  pause
  exit /b 0
)

echo.
echo Conectando ao repositorio...
git remote remove origin 2>nul
git remote add origin "%REPOURL%"

echo Enviando a branch main...
git push -u origin main
if errorlevel 1 goto erro

echo Enviando a branch development...
git push -u origin development
if errorlevel 1 goto erro

echo.
echo ==================================================
echo  Pronto. O projeto esta no GitHub.
echo  Abra: https://github.com/VnzzCampos/mina-infinita
echo ==================================================
echo.
pause
exit /b 0

:erro
echo.
echo ==================================================
echo  O envio falhou.
echo ==================================================
echo.
echo Causa mais comum: o Git pediu login e voce precisa autorizar.
echo Se abriu uma janela do navegador, faca login e rode de novo.
echo.
echo Copie a mensagem de erro acima e mostre ao Claude.
echo.
pause
exit /b 1
