
@echo off

rem Obtener el directorio actual del archivo batch
set "directorio_actual=%~dp0"
rem Cambiar al directorio actual
cd %directorio_actual%

echo Reiniciando git...
git reset --hard

echo Ejecutando git pull...
git pull  
rem https://git.storecheck.com/ko_sto/generate_report.git
