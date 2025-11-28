@echo off
set LOGFILE=run_full.log

(
echo -------------------------------
echo Iniciando proceso: %DATE% %TIME%
cd /d C:\KO\AS\GenerateReport

echo descargando git...
call download_git.bat >> git.log

echo corriendo scripts python...
py run_clean_old.py >> run_clean_old.log
py run_report.py >> run_report.log

echo Finalizado: %DATE% %TIME%
echo -------------------------------
) >> %LOGFILE% 2>&1
