from datetime import datetime
import threading
import time

from senders.telegram_sender import telegram_bot 
from senders.email_sender import email_senders
from reports.report_generator import report


class Launcher_Report():
    def __init__(self):
        self.group_files = []

    def runReport(self,info):
        print("Iniciando ejecución de reporte {} | {}".format(info['reportName'],datetime.now()))

        itemReport = report(info)

        if info["send_mail"] == True:
            mail = email_senders()
            mail.send_mail(itemReport.configuration)
        if 'send_mail_group_file' in info:
            if info['send_mail_group_file'] == True:
                self.group_files.append(itemReport.configuration['fileResult'])
        if info["send_telegram"] == True:
            # mandar a los chats configurados
            for chat in info['chat_telegram']:        
                bot = telegram_bot(chat)
                bot.send_document('tmp/' + itemReport.configuration['fileResult'],'{} del {} al {}'.format(itemReport.configuration['reportName'], itemReport.configuration['startDate'], itemReport.configuration['endDate']))

        print("Finalizando ejecución de reporte {} | {}".format(info['reportName'],datetime.now()))

    def execute_reports(self,listadoReportes=[]): 
        threads = list()                        # Almacenes de hilos
        threads_limit = 8                       # max hilos
        threads_total = len(listadoReportes)    # conteo de hilos requeridos
        threads_count = threads_total           # conteo de hilos faltantes
        # Revisa el elistado de reportes a generar
        for item in listadoReportes:
        
            # Ejecución de hilo
            t = threading.Thread(target=self.runReport, name=item['reportName'], args=(item,))
            threads.append(t)
            t.start()
            threads_count -= 1

            while threading.active_count() >= threads_limit:
                runing = threading.active_count()
                string = "Demasiados hilos activos, esperando 30 secs [{} activos, {} pendientes, {} total] ".format(str(runing) , threads_count, threads_total)
                print(string)
                time.sleep(30)
    
    def execute_reports_group(self,address_mail,dateStart,dateEnd,group_name="Grupo_reportes",listadoReportes=[]): 
        threads = list()                        # Almacenes de hilos
        threads_limit = 8                       # max hilos
        threads_total = len(listadoReportes)    # conteo de hilos requeridos
        threads_count = threads_total           # conteo de hilos faltantes
        
        # Revisa el elistado de reportes a generar
        for item in listadoReportes:
            print(len(self.group_files))
            # Ejecución de hilo
            t = threading.Thread(target=self.runReport, name=item['reportName'], args=(item,))
            threads.append(t)
            t.start()
            threads_count -= 1

            while threading.active_count() >= threads_limit:
                runing = threading.active_count()
                string = "Demasiados hilos activos, esperando 30 secs [{} activos, {} pendientes, {} total] ".format(str(runing) , threads_count, threads_total)
                print(string)
                time.sleep(30)
            
            #Espera a que se terminen de ejecutar los hilos
            for t in threads:
                t.join()
        
        if len(self.group_files) > 0 :
            mail = email_senders()
            mail.sendmail_group_file(dateStart,dateEnd,address_mail,group_name,self.group_files)