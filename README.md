# 📊 Generate Report — Sistema Automatizado Reporteador

## 📝 Descripción

Este proyecto permite **generar y enviar reportes automatizados** a partir de consultas SQL y plantillas en Excel. Los reportes pueden enviarse por **correo electrónico** o **Telegram**, y funcionan con rangos de fecha dinámicos mediante las etiquetas:

* `$startDate` y `$endDate` → para intervalos de tiempo
* `$filter` → para aplicar filtros adicionales reutilizando el mismo query

El código es compatible con **Windows y Linux**, permitiendo ejecutarse de manera:

* Manualmente de forma local
* Como tarea programada en Windows
* Como *cron job* en Linux

El objetivo principal es automatizar reportes recurrentes en un servidor, con logs, plantillas y manejo seguro de conexiones.

---

## 📂 Estructura del proyecto

```
GENERATE_REPORT/
│
├── config/                        # Archivos de configuración
│   └── configuration.cfg
│
├── connections/                   # Manejo de conexiones a BD
│   ├── postgresql/                # Conexiones PostgreSQL
│   │   ├── __init__.py
│   │   └── server_aws.py
│   │
│   ├── sqlserver/                 # Conexiones SQL Server
│   │   ├── __init__.py
│   │   └── server_sqlserver.py
│   │
│   ├── __init__.py
│   └── conexion_base.py           # Clase base de conexiones
│
├── layout/                        # Plantillas HTML y Excel
│   ├── mail.html
│   └── Operations Plantilla.xlsx
│
├── logs/                          # Registros de ejecución
│   ├── description.txt
│   └── reporter.log
│
├── reports/                       # Definiciones y creación de reportes
│   ├── reports_definitions/       # Definición de cada reporte (JSON + Python)
│   │   └── __init__.py
│   │   └── report_operations.py
│   │
│   ├── __init__.py
│   └── report_generator.py        # Generador de reportes (CSV/XLSX)
│
├── senders/                       # Envío de reportes
│   ├── __init__.py
│   ├── email_sender.py            # Envío por correo
│   └── telegram_sender.py         # Envío por Telegram
│
├── sql/                           # Consultas SQL
│   └── report_operations.sql
│
├── threads/                       # Manejo de hilos
│   ├── __init__.py
│   └── launcher.py
│
├── tmp/                           # Archivos temporales
│
├── utils/                         # Utilidades
│   ├── __init__.py
│   ├── date_utils.py              # Cálculo de rangos de fechas
│   ├── lector_config.py           # Lectura de configuración
│   └── logger.py                  # Manejo de logs
│
├── __init__.py
├── download_git.bat               # Actualización desde Git (Windows)
├── download_git.sh                # Actualización desde Git (Linux)
├── manual.py                      # Ejecución manual de reportes
├── requeriments.txt
├── run_clean_old.py               # Limpieza de archivos temporales
├── run_report_linux.py            # Ejecución de reportes (Linux)
├── run_report.py                  # Ejecución de reportes (Windows)
├── run.bat                        # Ejecución encadenada (Windows)
└── run.sh                         # Ejecución encadenada (Linux)
```

---

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/usuario/proyecto.git
cd GENERATE_REPORT
```

### 2. Instalar dependencias

```bash
pip install -r requeriments.txt
```

---

## ▶️ Uso

### 📌 En servidor Windows (Tarea Programada)

Ejecutar:

```
run.bat
```

### 📌 En servidor Linux (cron)

```
sudo run.sh
```

### 📌 Ejecución manual (Windows/Linux)

#### Ejecutar reporte manual:

```bash
cd /GENERATE_REPORT
python -m manual
```

#### Ejecutar un reporte específico:

```bash
cd /GENERATE_REPORT
python -m reports.reports_definitions.report_operations
```

---

## 🛠️ Configuración de un nuevo reporte

1. Crear un archivo nuevo dentro de:

```
/GENERATE_REPORT/reports/reports_definitions/new_report.py
```

**NOTA: Se puede puede utilizar reports/reports_definitions/plantilla_new_report.py para crear un nuevo reporte.**

2. Importar la clase Launcher_Report:

```python
from threads.launcher import Launcher_Report
```

3. Definir el arreglo de reportes:

```python
listadoReportes = []
```

4. Definir fechas y filtros:

```python
dateStart = '2025-01-01'
dateEnd = '2025-01-31'
filter_1 = 'and c.id = 1'
filter_2 = ''  # filtros pueden ir vacíos
```

5. Si el SQL usara los rangos de fechas y filtros adicionales, añadir al SQL las etiquetas:

* `$startDate` y `$endDate` → dentro de un BETWEEN
* `$filter` → al final de la cláusula WHERE

Ejemplo:

```sql
WHERE fecha BETWEEN '$startDate' AND '$endDate'
  AND col1 = 1
  $filter
```

6. Crear el JSON de configuración, se pueden crear varios:

```python
tmp = {
  'reportType' : 'xlsx',  #Tipo de reporte (xlsx, csv)
  'dateStart': dateStart, #Fecha de inicio
  'dateEnd' : dateEnd,    #Fenal final 
  'reportName' : 'Operations', #Nombre del reporte
  'reportLayout' : 'Operations Plantilla.xlsx', #Nombre del layout, debe existir en layouts/
  'reportSheets' : [ #Arreglo de las hojas
      #row:    Fila en la cual se empezaran a insertar los datos, considerar el layout
      #name:   Nombre de la hoja
      #sql:    Nombre del query, debe existir en sql/
      #filter: Filtros adicionales que se colocan en el query
    {'row': 3, 'name': 'TT', 'sql':'report_operations.sql', 'filter': filter_1 } ,
    {'row': 3, 'name': 'OP', 'sql':'report_operations.sql', 'filter': filter_2 } ,
  ],
  'send_mail' : True, #Indica si se enviara el reporte por correo (True,False) 
  'sendMails' : 'user@hotmail.com,user2@hotmail.com', #Correos a enviar, se puede dejar vacio
  'send_telegram' : True, #Indica si se enviara el reporte por telegram (True,False)
  'chat_telegram' : [config.get('telegram','CHAT')], #Grupo por el cual el bot enviara el reporte
  'connection' : 'database_sqlserver'  #Nombre de la conexion del query en configuration.cfg
}
```

7. Añadir cada JSON al arreglo y ejecutar:

```python
listadoReportes.append(tmp)
launcher = Launcher_Report()
launcher.execute_reports(listadoReportes)
```

Para enviar múltiples reportes en un solo correo:

```python
listadoReportes.append(tmp)
launcher = Launcher_Report()
address_mail = 'user@hotmail.com,user2@hotmail.com'
launcher.execute_reports_group(address_mail,dateStart,dateEnd,group_name="Grupo_reportes",listadoReportes)
```

---

## 👤 Autor

**Daniel Ignacio Arellano Ochoa**

* GitHub: @DanielIgnacioAO
* LinkedIn: https://www.linkedin.com/in/daniel-ignacio-arellano-ochoa-119372268/
