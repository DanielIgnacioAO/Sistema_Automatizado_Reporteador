from utils.date_utils import get_range_date
from threads.launcher import Launcher_Report
from utils.lector_config import config

listadoReportes = []
  
#Queremos que desde el dia 5 de cada mes se envie el reporte del mes actual
dateStart , dateEnd = get_range_date(5,1)
filter_1 = 'and c.id = 1'
filter_2 = 'and c.id = 2'
tmp = {
  'reportType' : 'xlsx',
  'dateStart': dateStart ,
  'dateEnd' : dateEnd,
  'reportName' : 'Operations' ,
  'reportLayout' : 'Operations Plantilla.xlsx' ,
  'reportSheets' : [
    {'row': 3, 'name': 'TT', 'sql':'report_operations.sql', 'filter': filter_1 } ,
    {'row': 3, 'name': 'OP', 'sql':'report_operations.sql', 'filter': filter_2 } ,
  ],
  'sendMails' : 'user@hotmail.com,user2@hotmail.com',
  'send_mail' : True ,
  'send_telegram' : True ,
  'chat_telegram' : [config.get('telegram','CHAT')] ,
  'connection' : 'database_sqlserver' 
}
listadoReportes.append(tmp)
 
launcher = Launcher_Report()
launcher.execute_reports(listadoReportes)
