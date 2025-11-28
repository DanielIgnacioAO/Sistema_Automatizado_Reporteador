import subprocess
import os
scripts = [
    "reports.reports_definitions.report_operations"
]
root = os.path.abspath(os.path.dirname(__file__))
for script in scripts:
    #Pruebas
    #subprocess.Popen(["cmd", "/k", f"python -m {script}"],creationflags=subprocess.CREATE_NEW_CONSOLE,cwd=root)
    
    #Produccion
    subprocess.Popen(["cmd", "/c", f"python -m {script}"],creationflags=subprocess.CREATE_NEW_CONSOLE,cwd=root)

