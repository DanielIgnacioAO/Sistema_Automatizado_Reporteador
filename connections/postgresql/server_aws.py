import boto3
import psycopg2
import json
import time

from connections.conexion_base import Conexion
from utils.logger import Logger
from utils.lector_config import config

class con_database_aws(Conexion):
    def __init__(self, name_report):

        # Configuración para el número de intentos y el tiempo de espera (en segundos)
        max_attempts = 5
        attempts = 0
        wait_time = 90  # 1 minuto en segundos

        #Obtencion de secret
        session = boto3.session.Session(
          aws_access_key_id=config.get('database_aws','AWS_ACCESS_KEY_ID'),
          aws_secret_access_key=config.get('database_aws','AWS_SECRET_ACCESS_KEY'),
          region_name=config.get('database_aws','REGION_NAME')
        )

        client = session.client(service_name='secretsmanager')
        response = client.get_secret_value(SecretId=config.get('database_aws','SECRETID'))
        secret = json.loads(response['SecretString'])

        # Intentar conexión con reintentos
        while attempts < max_attempts:
            try:
              self.conn = psycopg2.connect(
                host=config.get('database_aws','HOST'),
                port=secret.get('port', 5432),
                user=secret['username'],
                password=secret['password'],
                dbname=secret['database']
              )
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

        
