@echo off
chcp 65001 >nul
cd /d "%~dp0.."

echo ==================================================
echo  MINA INFINITA - Iniciar o Git local
echo ==================================================
echo.
echo Pasta do projeto: %CD%
echo.

where git >nul 2>&1
if errorlevel 1 (
  echo ERRO: o Git nao esta instalado ou nao esta no PATH.
  echo Instale em https://git-scm.com e rode este arquivo de novo.
  pause
  exit /b 1
)

if exist ".git" (
  echo O Git ja foi iniciado nesta pasta. Nada a fazer.
  echo.
  git status
  pause
  exit /b 0
)

echo Qual nome deve aparecer nos seus commits?
set /p GITNAME=Nome: 
echo Qual email da sua conta do GitHub?
set /p GITMAIL=Email: 

git init
git config user.name "%GITNAME%"
git config user.email "%GITMAIL%"
git branch -M main
git add .
git commit -m "Fase 1: estrutura do projeto, documentacao e padroes de arte"
git branch development

echo.
echo ==================================================
echo  Pronto. Repositorio local criado.
echo  Branches: main e development
echo ==================================================
echo.
echo Proximo passo: rode o 2-CONECTAR-GITHUB.bat
echo.
pause
