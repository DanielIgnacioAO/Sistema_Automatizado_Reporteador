import pyodbc
import time
import platform

from connections.conexion_base import Conexion
from utils.logger import Logger
from utils.lector_config import config

class con_database_sqlserver(Conexion):
    def __init__(self, name_report):

        # Configuración para el número de intentos y el tiempo de espera (en segundos)
        max_attempts = 5
        attempts = 0
        wait_time = 60  # 1 minuto en segundos


        # Conexión a SQL Server
        driver = ""
        if platform.system() == 'Windows' : driver = 'SQL Server'
        else : driver = config.get('database_sqlserver','DRIVER')
        connection_string = 'DRIVER={5};SERVER={0}.{1};DATABASE={2};UID={3};PWD={4}'.format(
            config.get('database_sqlserver', 'HOST'),
            config.get('database_sqlserver', 'SERVER'),
            config.get('database_sqlserver', 'DATABASE'),
            config.get('database_sqlserver', 'USER'),
            config.get('database_sqlserver', 'PASSWORD'),
            '{SQL Server}'
        )


        # Intentar conexión con reintentos
        while attempts < max_attempts:
            try:
                self.conn = pyodbc.connect(connection_string)
                break
            except Exception as e:
              attempts += 1
              Logger.write_info(f"{name_report} No se pudo realizar conexión a la base de datos [{attempts}/{max_attempts}]",print_console=True)
              if attempts < max_attempts:
                time.sleep(wait_time)
              else:
                Logger.write_error(f"{name_report} No se pudo realizar conexión a la base de datos [END]")
                Logger.write_error(e)
                raise e
    
    def close_connection(self):
       self.conn.close()
    
    def consultar(self, sql, filter, star_date, end_date):
        with open('sql/' + sql, "r",encoding="utf-8", errors="ignore") as file:
          sql = file.read()

        sql = sql.replace('$startDate', star_date)
        sql = sql.replace('$endDate', end_date)
        sql = sql.replace('$filter', filter)

        cursor = self.conn.cursor()
        cursor.execute(sql)
        data = cursor.fetchall()
        columnas = cursor.description
        return data, columnas

        
