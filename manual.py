from utils.date_utils import get_range_date
from threads.launcher import Launcher_Report
from utils.lector_config import config

listadoReportes = []
  
dateStart , dateEnd = get_range_date(1,1)
tmp = {
  'reportType' : 'xlsx',
  'dateStart': dateStart ,
  'dateEnd' : dateEnd,
  'reportName' : 'Reporte_Venezuela_TT_OP' ,
  'reportLayout' : 'Venezuela_General_TT_OP_2025_Plantilla.xlsx' ,
  'reportSheets' : [
    {'row': 3, 'name': 'TT', 'sql':'Venezuela_General_TT_2025.sql', 'filter': "" } ,
    {'row': 3, 'name': 'OP', 'sql':'Venezuela_General_OP_2025.sql', 'filter': "" } ,
  ],
  'sendMails' : 'darellano@storecheck.com,jasbleidy.conde@kof.com,jssanchez@storecheck.com',
  'send_mail' : True ,
  'send_telegram' : True ,
  'chat_telegram' : [config.get('telegram','CHAT_TEST')] ,
  'connection' : 'kocaribe' 
}
listadoReportes.append(tmp)
 
launcher = Launcher_Report()
launcher.execute_reports(listadoReportes)
