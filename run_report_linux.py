import subprocess
import os 

scripts = [
    "reports.reports_definitions.report_operations"
]

# Carpeta de logs
log_dir = "/home/rocky/reportes/generate_report/logs"
os.makedirs(log_dir, exist_ok=True)

# Directorio raíz donde están los módulos
root = os.path.abspath(os.path.dirname(__file__))

processes = []

for script in scripts:
    logfile_path = os.path.join(log_dir, f"{script}.log")
    log_file = open(logfile_path, "w")  # abre el log en modo append
    proc = subprocess.Popen(
        ["python3","-m", script],
        stdout=log_file,
        stderr=subprocess.STDOUT,
        cwd=root
    )
    processes.append((script, proc, logfile_path))