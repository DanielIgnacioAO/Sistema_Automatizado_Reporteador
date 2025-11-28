#!/bin/bash

LOGFILE="run_full.log"

{
    echo "-------------------------------"
    echo "Iniciando proceso: $(date)"

    cd /home/rocky/reportes/generate_report || {
        echo "Error al cambiar de directorio"
        exit 1
    }

    echo "Descargando git..."
    bash download_git.sh >> git.log

    echo "Corriendo scripts Python..."
    python3 run_clean_old.py >> run_clean_old.log
    python3 run_report_linux.py >> run_report.log

    echo "Finalizado: $(date)"
    echo "-------------------------------"
} >> "$LOGFILE" 2>&1
