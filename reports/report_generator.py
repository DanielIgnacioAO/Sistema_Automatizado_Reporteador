from openpyxl import load_workbook, Workbook
import shutil
import csv
from datetime import datetime

from utils.logger import Logger
from connections.conexion_base import Conexion


class report:
    def __init__(self, properties):
        #DATE
        date = datetime.now().strftime("%Y%m%d")

        #EXTENSION and ReportType
        ext = 'xlsx'
        if properties['reportLayout'] == '' :
            requireLayout = False
        else: 
            requireLayout = True
            tmpExt = properties['reportLayout'].split('.')
            ext = tmpExt[len(tmpExt)-1]

        reportType = "xlsx"
        if 'reportType' in properties:
          reportType = properties['reportType']
          if reportType == "csv":
            ext = "csv"

        # resetea conexión por default 
        connection = 'database_sqlserver'
        if 'connection' in properties:
          connection = properties['connection']    

        self.configuration = {
          "startDate" : properties['dateStart'],
          "endDate" : properties['dateEnd'],
          "reportName" : properties['reportName'],
          "requireLayout" : requireLayout,
          "layout" : properties['reportLayout'],
          'fileResult' : date + '_' + properties['reportName'] + '_' + datetime.strptime(properties['dateStart'],"%Y-%m-%d").strftime("%Y%m%d") + '_al_' + datetime.strptime(properties['dateEnd'],"%Y-%m-%d").strftime("%Y%m%d") + '.' + ext,
          'reportSheets' : properties['reportSheets'] ,
          "date" : date ,
          "sharePoint" : False,
          "templateMail" : 'mail.html' ,
          "sendMails" : properties['sendMails'],
          'connection' : connection ,
          "reportType" : reportType
        }

        if "templateMail" in properties:
            self.configuration['templateMail'] = properties['templateMail']

        Logger.write_info(f"[{date}]{self.configuration['reportName']} Se ha iniciado la construcción del reporte")
        self.conexion = Conexion.create_connection(self.configuration['connection'],self.configuration['reportName'])
        # generar layout
        if properties['reportType'] == 'csv':
          Logger.write_info(f"[{date}]{self.configuration['reportName']} Iniciando reporte en CSV")
          self.constructCSV()
        else:
          Logger.write_info(f"[{date}]{self.configuration['reportName']} Iniciando reporte en XLSX")
          if self.configuration['requireLayout']:     
            shutil.copy2('layout/' + self.configuration['layout'] , 'tmp/' + self.configuration['fileResult'])
            self.fill_report()        
          else:
            self.create_and_fill()

        Logger.write_info(f"[{date}]{self.configuration['reportName']} Se ha finalizado el reporte")

    def constructCSV(self):
      
        # Archivo CSV de salida
        output_file = 'tmp/{}'.format(self.configuration['fileResult'])

        for number, hoja in enumerate(self.configuration['reportSheets']):

            data, columnas = self.conexion.consultar(
            hoja['sql'],
            hoja['filter'],
            self.configuration['startDate'],
            self.configuration['endDate']
            )

            # Obtener los nombres de las columnas
            column_names = [column[0] for column in columnas]

            # Escribir los resultados en el archivo CSV
            with open(output_file, 'a', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.writer(csvfile, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)

                # Escribir los nombres de las columnas solo una vez por archivo
                if number == 0:
                    writer.writerow(column_names)

                # Procesar y escribir los resultados por partes (chunks)
                chunk_size = 500  # Número de filas por chunk
                total_rows_written = 0  # Llevar un conteo de cuántas filas se han escrito

                for i in range(0, len(data), chunk_size):
                    rows  = data[i:i+chunk_size]
                    for row in rows:
                       writer.writerow(row)
                    csvfile.flush() # Forzar escritura al disco después de cada chunk

                    # Actualizar el número total de filas escritas
                    total_rows_written += len(rows)

                    # Mostrar progreso
                    Logger.write_info(f"Se han escrito {total_rows_written} filas hasta ahora.",True)
                Logger.write_info(f"{self.configuration['reportName']} [{number}] Se ha escrito sobre la hoja {hoja['name']}")
        self.conexion.close_connection()

    def fill_report(self):
        
        wb = load_workbook('tmp/{}'.format(self.configuration['fileResult']))
            
        for number, hoja in enumerate(self.configuration['reportSheets']):
            data, columnas = self.conexion.consultar(
            hoja['sql'],
            hoja['filter'],
            self.configuration['startDate'],
            self.configuration['endDate']
            )
               
            # wb = load_workbook('tmp/{}'.format(self.configuration['fileResult']))
            sheet = wb[hoja['name']]
            # Encuentra la próxima fila vacía en la hoja de trabajo
            # next_row = sheet.max_row + 1
            next_row = hoja['row'] + 1
            
            # Escribir los datos en la hoja existente
            for row_index, row_data in enumerate(data):
                for col_index, value in enumerate(row_data):
                    sheet.cell(row=next_row + row_index, column=col_index + 1).value = value    

            Logger.write_info(f"{self.configuration['reportName']} [{number}] Se ha escrito sobre la hoja {hoja['name']}")

        wb.save('tmp/{}'.format(self.configuration['fileResult']))  
        self.conexion.close_connection() 

    def create_and_fill(self):
        
        # new excel
        wb = Workbook()
        
        # Eliminar la hoja por defecto
        if "Sheet" in wb.sheetnames:
          del wb["Sheet"]
        
        for number, hoja in enumerate(self.configuration['reportSheets']):
            data, columnas = self.conexion.consultar(
            hoja['sql'],
            hoja['filter'],
            self.configuration['startDate'],
            self.configuration['endDate']
            )

            # Obtener los nombres de las columnas
            column_names = [column[0] for column in columnas]

            # Crear una nueva hoja en el libro de trabajo
            sheet = wb.create_sheet(title=hoja['name'])

            # Escribir los nombres de las columnas en la primera fila
            for col_idx, column_name in enumerate(column_names, start=1):
                sheet.cell(row=1, column=col_idx, value=column_name)

            # Obtener los datos y escribirlos en el archivo Excel
            for row_index, row_data in enumerate(data, start=2):  # Empezamos desde la segunda fila
                for col_index, value in enumerate(row_data, start=1):
                    sheet.cell(row=row_index, column=col_index, value=value)

            Logger.write_info(f"{self.configuration['reportName']} [{number}] Se ha escrito sobre la hoja {hoja['name']}")

        wb.save('tmp/{}'.format(self.configuration['fileResult'])) 
        self.conexion.close_connection()

    