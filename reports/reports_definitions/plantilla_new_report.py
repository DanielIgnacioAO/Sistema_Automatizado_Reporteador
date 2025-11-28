#Librerias obligatorias
from threads.launcher import Launcher_Report

#Librerias opcionales
from utils.date_utils import get_range_date
from utils.lector_config import config

#Arreglo de reportes
listadoReportes = [] 
  
#Definición defechas de inicio y fin del reporte
#En este ejemplo queremos que desde el dia 5 de cada mes se envie el reporte del mes actual
dateStart , dateEnd = get_range_date(5,1)

#Definición de filtros particulares, utiles para reutilizar un query que solamente cambian por condifiones
filter_1 = 'and c.id = 1'
filter_2 = 'and c.id = 2'

#Estructura base 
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
#Añadimos al arreglo
listadoReportes.append(tmp) 

#Se crea un objeto del tipo Launcher_Report y con execute_reportes enviamos el reporte
#Con la funcion execute_reports_group() se puede enviar varios reportes en un mismo correo
launcher = Launcher_Report() 
launcher.execute_reports(listadoReportes)
